import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.jayway.jsonpath.Configuration;
import com.jayway.jsonpath.InvalidJsonException;
import com.jayway.jsonpath.JsonPath;
import com.jayway.jsonpath.PathNotFoundException;
import com.jayway.jsonpath.spi.json.JacksonJsonProvider;
import com.jayway.jsonpath.spi.mapper.JacksonMappingProvider;
import com.thoughtworks.gauge.BeforeScenario;
import com.thoughtworks.gauge.ContinueOnFailure;
import com.thoughtworks.gauge.ExecutionContext;
import com.thoughtworks.gauge.Gauge;
import com.thoughtworks.gauge.Step;
import com.thoughtworks.gauge.datastore.ScenarioDataStore;

import java.io.IOException;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.StandardOpenOption;
import java.time.Duration;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.ArrayList;
import java.util.Collection;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import static org.assertj.core.api.Assertions.assertThat;

public class ApiStep {

    private static final String SKIP = "__SKIP__";
    private static final String NULL = "__NULL__";
    private static final String REASON_NOT_CHECKED = "không kiểm";
    private static final Map<String, String> WORDS = Map.of(
            "không gửi", SKIP, "gửi null", NULL, "để trống", "");
    private static final Map<String, String> ROOMS = Map.of(
            "tạm", ":SC_roomId", "tạm 2", ":SC_roomId2");
    private static final Map<String, String> BOOKINGS = Map.of(
            "A", ":SC_bookingA", "B", ":SC_bookingB", "mới", ":SC_bookingId");
    private static final Pattern VARIABLE = Pattern.compile("\\$\\{:(\\w+)}");
    private static final Pattern WHOLE_VARIABLE = Pattern.compile(":((?:SC|TMP)_\\w+)");
    private static final Pattern NOW = Pattern.compile(":now_\\[([+-]\\d+)([+-]\\d+)([+-]\\d+)]_\\[([^]]+)]");
    private static final Pattern DAY = Pattern.compile("ngày (\\d+)");
    private static final Pattern REPEAT = Pattern.compile("\\{(\\d+) (?:(?:chữ|số) (\\S)|dấu cách)}");
    private static final Pattern BOOKING_BY_ID = Pattern.compile("/api/booking/(\\d+)");
    private static final Pattern ROOM_BY_ID = Pattern.compile("/api/room/(\\d+)");
    private static final String LOGIN_PATH = "/api/auth/login";
    private static final Duration LOGIN_WAIT = Duration.ofSeconds(5);
    private static final int LOGIN_WAITS = 12;
    private static final Set<String> PROTECTED_ROOMS = Set.of("1", "2", "3");

    private static final ObjectMapper JSON = new ObjectMapper()
            .enable(DeserializationFeature.FAIL_ON_TRAILING_TOKENS);
    private static final Configuration JSON_PATH = Configuration.builder()
            .jsonProvider(new JacksonJsonProvider())
            .mappingProvider(new JacksonMappingProvider())
            .build();
    private static final HttpClient HTTP = HttpClient.newBuilder()
            .version(HttpClient.Version.HTTP_1_1)
            .connectTimeout(Duration.ofSeconds(30))
            .build();

    private final Map<String, String> headers = new LinkedHashMap<>();
    private Map<String, Object> body;
    private String rawBody;
    private HttpResponse<String> response;

    @BeforeScenario
    public void startEvidence(ExecutionContext context) {
        writeEvidence("\n=== " + context.getCurrentSpecification().getName()
                + " | " + context.getCurrentScenario().getName());
    }

    @Step("thêm header <tên> là <giá trị>")
    public void addHeader(String name, String value) {
        headers.put(name, resolve(value));
    }

    @Step("đặt trường body <đường dẫn> kiểu <kiểu> là <giá trị>")
    public void setBodyField(String path, String type, String value) {
        if (body == null) {
            body = new LinkedHashMap<>();
        }
        String resolved = resolve(value);
        String[] keys = path.split("\\.");
        Map<String, Object> target = body;
        for (int i = 0; i < keys.length - 1; i++) {
            target = child(target, keys[i]);
        }
        String key = keys[keys.length - 1];
        if (SKIP.equals(resolved)) {
            target.remove(key);
        } else if (NULL.equals(resolved)) {
            target.put(key, null);
        } else if ("chuỗi".equals(type)) {
            target.put(key, resolved);
        } else if ("json".equals(type)) {
            target.put(key, parse(resolved));
        } else {
            throw new IllegalArgumentException("Kiểu phải là \"chuỗi\" hoặc \"json\", nhận được: " + type);
        }
    }

    @Step("dùng body thô <nội dung>")
    public void useRawBody(String content) {
        rawBody = resolve(content);
    }

    @Step("gửi <method> đến <đường dẫn>")
    public void send(String method, String path) {
        String resolvedPath = withoutSkippedParams(resolve(path)).replace(" ", "%20");
        String content = rawBody != null ? rawBody : body == null ? null : toJson(body);
        Map<String, String> sentHeaders = new LinkedHashMap<>(headers);
        headers.clear();
        body = null;
        rawBody = null;
        response = null;
        response = execute(method, resolvedPath, sentHeaders, content);
        trackCreatedData(method, resolvedPath);
    }

    @Step("đặt biến <tên> bằng <giá trị>")
    public void setVariable(String name, String value) {
        saveVariable(name, resolve(value));
    }

    @Step("đặt biến <tên> bằng số phòng <phòng>")
    public void setRoomVariable(String name, String room) {
        setVariable(name, ROOMS.getOrDefault(room, room));
    }

    @Step("đặt biến <tên> bằng mã booking <booking>")
    public void setBookingVariable(String name, String booking) {
        setVariable(name, BOOKINGS.getOrDefault(booking, booking));
    }

    @Step("lưu <jsonpath> vào biến <tên>")
    public void saveJsonValue(String path, String name) {
        saveVariable(name, asText(read(path)));
    }

    @Step("lưu cookie <cookie> vào biến <tên>")
    public void saveCookie(String cookie, String name) {
        Pattern pattern = Pattern.compile("(?:^|;\\s*)" + Pattern.quote(cookie) + "=([^;]+)");
        String value = currentResponse().headers().allValues("Set-Cookie").stream()
                .map(pattern::matcher)
                .filter(Matcher::find)
                .map(matcher -> matcher.group(1))
                .findFirst()
                .orElseThrow(() -> new IllegalStateException("Response không có cookie " + cookie));
        saveVariable(name, value);
    }

    @ContinueOnFailure
    @Step("kiểm tra status bằng <status>")
    public void checkStatus(String status) {
        assertThat(currentResponse().statusCode())
                .as("Status, body nhận được: %s", shorten(currentResponse().body()))
                .isEqualTo(Integer.parseInt(resolve(status)));
    }

    @ContinueOnFailure
    @Step("kiểm tra status thuộc <các status>")
    public void checkStatusIn(String statuses) {
        assertThat(String.valueOf(currentResponse().statusCode()))
                .as("Status, body nhận được: %s", shorten(currentResponse().body()))
                .matches(statuses.replace("xx", "\\d\\d").replace(" hoặc ", "|"));
    }

    @ContinueOnFailure
    @Step("kiểm tra header <tên> chứa <giá trị>")
    public void checkHeader(String name, String value) {
        assertThat(currentResponse().headers().firstValue(name).orElse(""))
                .as("Header %s", name)
                .contains(resolve(value));
    }

    @ContinueOnFailure
    @Step("kiểm tra <jsonpath> bằng <giá trị>")
    public void checkEquals(String path, String expected) {
        assertThat(asText(read(path))).as(resolve(path)).isEqualTo(resolve(expected));
    }

    @ContinueOnFailure
    @Step("kiểm tra <jsonpath> khác <giá trị>")
    public void checkNotEquals(String path, String unexpected) {
        assertThat(asText(read(path))).as(resolve(path)).isNotEqualTo(resolve(unexpected));
    }

    @ContinueOnFailure
    @Step("kiểm tra lý do từ chối có <lý do>")
    public void checkReason(String reason) {
        if (REASON_NOT_CHECKED.equals(reason)) {
            writeEvidence("-- Không kiểm lý do, chỉ ghi lại body ở trên");
            return;
        }
        checkEquals("$.errorCode", "400");
        checkEquals("$.error", "BAD_REQUEST");
        checkContains("$.fieldErrors", reason);
    }

    @ContinueOnFailure
    @Step("kiểm tra <jsonpath> lớn hơn <số>")
    public void checkGreaterThan(String path, String number) {
        Object actual = read(path);
        assertThat(actual).as(resolve(path)).isInstanceOf(Number.class);
        assertThat(((Number) actual).doubleValue()).as(resolve(path))
                .isGreaterThan(Double.parseDouble(resolve(number)));
    }

    @ContinueOnFailure
    @Step("kiểm tra <jsonpath> chứa <giá trị>")
    public void checkContains(String path, String expected) {
        assertThat(asText(read(path))).as(resolve(path)).contains(resolve(expected));
    }

    @ContinueOnFailure
    @Step("kiểm tra <jsonpath> khớp mẫu <regex>")
    public void checkMatches(String path, String regex) {
        assertThat(asText(read(path))).as(resolve(path))
                .matches(Pattern.compile(resolve(regex), Pattern.DOTALL));
    }

    @ContinueOnFailure
    @Step("kiểm tra <jsonpath> có kiểu <kiểu>")
    public void checkType(String path, String type) {
        assertThat(typeOf(read(path))).as("Kiểu của %s", resolve(path)).isEqualTo(type);
    }

    @ContinueOnFailure
    @Step("kiểm tra <jsonpath> có <số lượng> phần tử")
    public void checkSize(String path, String size) {
        Object actual = read(path);
        assertThat(actual).as(resolve(path)).isInstanceOf(Collection.class);
        assertThat((Collection<?>) actual).as(resolve(path)).hasSize(Integer.parseInt(resolve(size)));
    }

    @ContinueOnFailure
    @Step("kiểm tra có trường <jsonpath>")
    public void checkExists(String path) {
        assertThat(exists(path))
                .as("%s có trong body: %s", resolve(path), shorten(currentResponse().body()))
                .isTrue();
    }

    @ContinueOnFailure
    @Step("kiểm tra không có trường <jsonpath>")
    public void checkNotExists(String path) {
        assertThat(exists(path))
                .as("%s có trong body: %s", resolve(path), shorten(currentResponse().body()))
                .isFalse();
    }

    @ContinueOnFailure
    @Step("dọn mọi booking do scenario tạo")
    public void deleteCreatedBookings() {
        Set<String> bookings = tracked("createdBookings");
        for (String room : tracked("createdRooms")) {
            Set<String> ids = bookingIdsOfRoom(room);
            ids.removeAll(tracked("existingBookings"));
            bookings.addAll(ids);
        }
        List<String> remaining = new ArrayList<>();
        for (String booking : new ArrayList<>(bookings)) {
            int status = executeAsAdmin("DELETE", "/api/booking/" + booking).statusCode();
            if (isGone("booking", booking, status)) {
                bookings.remove(booking);
            } else {
                remaining.add(booking + " (status " + status + ")");
            }
        }
        reportRemaining("booking", remaining);
    }

    @ContinueOnFailure
    @Step("dọn mọi phòng do scenario tạo")
    public void deleteCreatedRooms() {
        List<String> remaining = new ArrayList<>();
        for (String room : new ArrayList<>(tracked("createdRooms"))) {
            int status = executeAsAdmin("DELETE", "/api/room/" + room).statusCode();
            if (isGone("phòng", room, status)) {
                tracked("createdRooms").remove(room);
            } else {
                remaining.add(room + " (status " + status + ")");
            }
        }
        reportRemaining("phòng", remaining);
    }

    private HttpResponse<String> executeAsAdmin(String method, String path) {
        HttpResponse<String> result = execute(method, path, adminHeaders(), null);
        if (result.statusCode() != 403) {
            return result;
        }
        writeEvidence("?? Token đã hết hiệu lực, đăng nhập lại để dọn dữ liệu");
        HttpResponse<String> previous = response;
        response = execute("POST", LOGIN_PATH, Map.of(), toJson(Map.of(
                "username", environment("adminUsername"), "password", environment("adminPassword"))));
        saveCookie("token", "SC_token");
        response = previous;
        return execute(method, path, adminHeaders(), null);
    }

    private Set<String> bookingIdsOfRoom(String room) {
        HttpResponse<String> list = executeAsAdmin("GET", "/api/booking?roomid=" + room);
        assertThat(list.statusCode()).as("Đọc booking của phòng tạm %s", room).isEqualTo(200);
        List<Object> ids = JsonPath.using(JSON_PATH).parse(list.body()).read("$.bookings[*].bookingid");
        Set<String> result = new LinkedHashSet<>();
        ids.forEach(id -> result.add(String.valueOf(id)));
        return result;
    }

    private static boolean isGone(String kind, String id, int status) {
        if (status == 404) {
            writeEvidence("?? Khi dọn, " + kind + " " + id + " đã biến mất sẵn");
        }
        return status == 202 || status == 404;
    }

    private HttpResponse<String> execute(String method, String path, Map<String, String> requestHeaders,
                                         String content) {
        HttpResponse<String> result = sendOnce(method, path, requestHeaders, content);
        for (int wait = 1; wait <= LOGIN_WAITS && LOGIN_PATH.equals(path) && isServerDown(result); wait++) {
            writeEvidence("?? Web đang tạm ngừng, chờ " + LOGIN_WAIT.toSeconds() + " giây rồi đăng nhập lại");
            pause(LOGIN_WAIT);
            result = sendOnce(method, path, requestHeaders, content);
        }
        return result;
    }

    private static boolean isServerDown(HttpResponse<String> result) {
        return result.statusCode() >= 502 && result.statusCode() <= 504;
    }

    private static void pause(Duration duration) {
        try {
            Thread.sleep(duration.toMillis());
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException("Bị ngắt khi chờ web hoạt động lại", e);
        }
    }

    private HttpResponse<String> sendOnce(String method, String path, Map<String, String> requestHeaders,
                                          String content) {
        guardSharedData(method, path);
        Map<String, String> effective = new LinkedHashMap<>(requestHeaders);
        if (content != null) {
            effective.putIfAbsent("Content-Type", "application/json");
        }
        HttpRequest.Builder request = HttpRequest.newBuilder(URI.create(environment("baseUrl") + path))
                .timeout(Duration.ofSeconds(Long.parseLong(environment("requestTimeoutSeconds"))))
                .method(method, content == null
                        ? HttpRequest.BodyPublishers.noBody()
                        : HttpRequest.BodyPublishers.ofString(content, StandardCharsets.UTF_8));
        effective.forEach((name, value) -> {
            if (!SKIP.equals(value)) {
                request.header(name, value);
            }
        });
        writeEvidence(">> " + method + " " + path + " " + effective + (content == null ? "" : "\n   " + content));
        try {
            HttpResponse<String> result = HTTP.send(request.build(),
                    HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            writeEvidence("<< " + result.statusCode() + " " + result.body());
            return result;
        } catch (IOException e) {
            writeEvidence("<< Lỗi kết nối: " + e);
            throw new IllegalStateException("Không gọi được " + method + " " + path + ": " + e, e);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException("Bị ngắt khi gọi " + method + " " + path, e);
        }
    }

    private void guardSharedData(String method, String path) {
        if (!"DELETE".equals(method) && !"PUT".equals(method)) {
            return;
        }
        Matcher booking = BOOKING_BY_ID.matcher(path);
        if (booking.matches() && !tracked("createdBookings").contains(booking.group(1))) {
            throw new IllegalStateException("Không được sửa hoặc xóa booking không do scenario tạo: " + path);
        }
        Matcher room = ROOM_BY_ID.matcher(path);
        if (room.matches() && (PROTECTED_ROOMS.contains(room.group(1))
                || !tracked("createdRooms").contains(room.group(1)))) {
            throw new IllegalStateException("Không được sửa hoặc xóa phòng không do scenario tạo: " + path);
        }
    }

    private void trackCreatedData(String method, String path) {
        int status = response.statusCode();
        if ("POST".equals(method) && status == 201) {
            if (path.equals("/api/booking") && exists("$.bookingid")) {
                tracked("createdBookings").add(asText(read("$.bookingid")));
            } else if (path.equals("/api/room") && exists("$.roomid")) {
                String room = asText(read("$.roomid"));
                tracked("createdRooms").add(room);
                tracked("existingBookings").addAll(bookingIdsOfRoom(room));
            }
        } else if ("DELETE".equals(method) && status == 202) {
            Matcher booking = BOOKING_BY_ID.matcher(path);
            Matcher room = ROOM_BY_ID.matcher(path);
            if (booking.matches()) {
                tracked("createdBookings").remove(booking.group(1));
            } else if (room.matches()) {
                tracked("createdRooms").remove(room.group(1));
            }
        }
    }

    @SuppressWarnings("unchecked")
    private static Set<String> tracked(String key) {
        Set<String> ids = (Set<String>) ScenarioDataStore.get(key);
        if (ids == null) {
            ids = new LinkedHashSet<>();
            ScenarioDataStore.put(key, ids);
        }
        return ids;
    }

    private static void reportRemaining(String kind, List<String> remaining) {
        if (!remaining.isEmpty()) {
            writeEvidence("!! Chưa dọn được " + kind + ": " + remaining);
        }
        assertThat(remaining).as("Chưa dọn được %s", kind).isEmpty();
    }

    private static Map<String, String> adminHeaders() {
        return Map.of("Cookie", "token=" + variable("SC_token"));
    }

    private HttpResponse<String> currentResponse() {
        if (response == null) {
            throw new IllegalStateException("Chưa có response nào trong scenario này");
        }
        return response;
    }

    private Object read(String path) {
        String resolved = resolve(path);
        String content = currentResponse().body();
        if (content == null || content.isBlank()) {
            throw new AssertionError("Body rỗng, không có " + resolved);
        }
        try {
            return JsonPath.using(JSON_PATH).parse(content).read(resolved);
        } catch (PathNotFoundException e) {
            throw new AssertionError("Không có " + resolved + " trong body: " + shorten(content));
        } catch (InvalidJsonException e) {
            throw new AssertionError("Body không phải JSON: " + shorten(content));
        }
    }

    private boolean exists(String path) {
        String content = currentResponse().body();
        if (content == null || content.isBlank()) {
            return false;
        }
        try {
            Object value = JsonPath.using(JSON_PATH).parse(content).read(resolve(path));
            return JsonPath.isPathDefinite(resolve(path)) || !((Collection<?>) value).isEmpty();
        } catch (PathNotFoundException | InvalidJsonException e) {
            return false;
        }
    }

    private static String withoutSkippedParams(String path) {
        int query = path.indexOf('?');
        if (query < 0) {
            return path;
        }
        List<String> params = new ArrayList<>(List.of(path.substring(query + 1).split("&")));
        params.removeIf(param -> param.endsWith("=" + SKIP));
        return path.substring(0, query) + (params.isEmpty() ? "" : "?" + String.join("&", params));
    }

    private static String resolve(String text) {
        if (WORDS.containsKey(text)) {
            return WORDS.get(text);
        }
        Matcher whole = WHOLE_VARIABLE.matcher(text);
        if (whole.matches()) {
            return variable(whole.group(1));
        }
        Matcher day = DAY.matcher(text);
        if (day.matches()) {
            return resolve(":now_[+" + day.group(1) + "+0+1]_[yyyy-MM-dd]");
        }
        String result = VARIABLE.matcher(text
                        .replace("{phòng tạm}", "${:SC_roomId}")
                        .replace("{booking A}", "${:SC_bookingA}"))
                .replaceAll(match -> Matcher.quoteReplacement(variable(match.group(1))));
        result = NOW.matcher(result).replaceAll(match -> Matcher.quoteReplacement(LocalDateTime.now()
                .plusYears(Long.parseLong(match.group(3)))
                .plusMonths(Long.parseLong(match.group(2)))
                .plusDays(Long.parseLong(match.group(1)))
                .format(DateTimeFormatter.ofPattern(match.group(4)))));
        return REPEAT.matcher(result).replaceAll(match -> Matcher.quoteReplacement(
                (match.group(2) == null ? " " : match.group(2)).repeat(Integer.parseInt(match.group(1)))));
    }

    private static void saveVariable(String name, String value) {
        ScenarioDataStore.put("var." + name.replaceFirst("^:", ""), value);
    }

    private static String variable(String name) {
        Object value = ScenarioDataStore.get("var." + name);
        return value != null ? value.toString() : environment(name);
    }

    private static String environment(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) {
            throw new IllegalStateException("Chưa có biến " + name + " trong scenario hoặc trong env/");
        }
        return value.trim();
    }

    @SuppressWarnings("unchecked")
    private static Map<String, Object> child(Map<String, Object> parent, String key) {
        return (Map<String, Object>) parent.computeIfAbsent(key, ignored -> new LinkedHashMap<String, Object>());
    }

    private static Object parse(String json) {
        try {
            return JSON.readValue(json, Object.class);
        } catch (JsonProcessingException e) {
            throw new IllegalArgumentException("Không phải JSON hợp lệ: " + json, e);
        }
    }

    private static String toJson(Object value) {
        try {
            return JSON.writeValueAsString(value);
        } catch (JsonProcessingException e) {
            throw new IllegalArgumentException("Không chuyển được sang JSON", e);
        }
    }

    private static String asText(Object value) {
        return value instanceof String ? (String) value : toJson(value);
    }

    private static String typeOf(Object value) {
        if (value instanceof String) {
            return "chuỗi";
        }
        if (value instanceof Number) {
            return "số";
        }
        if (value instanceof Boolean) {
            return "logic";
        }
        if (value instanceof Collection) {
            return "mảng";
        }
        return value == null ? "null" : "object";
    }

    private static String shorten(String text) {
        return text == null || text.length() <= 500 ? text : text.substring(0, 500) + "...";
    }

    private static void writeEvidence(String text) {
        Object token = ScenarioDataStore.get("var.SC_token");
        String masked = (token == null ? text : text.replace(token.toString(), "***"))
                .replaceAll("(\"password\"\\s*:\\s*\")[^\"]*", "$1***");
        Gauge.writeMessage("%s", masked);
        try {
            Path file = Path.of(environment("logs_directory"), "api-evidence.log");
            Files.createDirectories(file.toAbsolutePath().getParent());
            Files.writeString(file, masked + System.lineSeparator(),
                    StandardOpenOption.CREATE, StandardOpenOption.APPEND);
        } catch (IOException e) {
            throw new IllegalStateException("Không ghi được log request và response", e);
        }
    }
}
