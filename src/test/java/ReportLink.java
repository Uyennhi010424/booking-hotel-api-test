import com.sun.net.httpserver.HttpExchange;
import com.sun.net.httpserver.HttpServer;
import com.thoughtworks.gauge.AfterSuite;

import java.io.File;
import java.io.IOException;
import java.net.ConnectException;
import java.net.HttpURLConnection;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.SocketTimeoutException;
import java.net.URI;
import java.net.URISyntaxException;
import java.net.URLConnection;
import java.net.URLDecoder;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Duration;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;

public class ReportLink {

    private static final int FIRST_PORT = 8899;
    private static final int LAST_PORT = 8909;
    private static final Duration LIFETIME = Duration.ofHours(8);

    @AfterSuite
    public void showLink() {
        Path report = Path.of(System.getenv("gauge_reports_dir"), "html-report").toAbsolutePath().normalize();
        try {
            Files.createDirectories(report);
            print("XEM KẾT QUẢ (Ctrl + bấm chuột): " + address(report));
        } catch (IOException | RuntimeException e) {
            print("XEM KẾT QUẢ: mở file " + report.resolve("index.html"));
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
        }
    }

    public static void main(String[] args) throws IOException {
        Path root = Path.of(args[0]);
        HttpServer server = HttpServer.create(
                new InetSocketAddress(InetAddress.getLoopbackAddress(), Integer.parseInt(args[1])), 0);
        server.createContext("/", exchange -> respond(root, exchange));
        server.start();
        Executors.newSingleThreadScheduledExecutor()
                .schedule(() -> System.exit(0), LIFETIME.toMinutes(), TimeUnit.MINUTES);
    }

    private static void print(String text) {
        byte[] line = ("\n>>> " + text + "\n\n").getBytes(StandardCharsets.UTF_8);
        System.out.write(line, 0, line.length);
        System.out.flush();
    }

    private static String address(Path report) throws IOException, InterruptedException {
        for (int port = FIRST_PORT; port <= LAST_PORT; port++) {
            String owner = ownerOf(port);
            if (report.toString().equals(owner)) {
                return url(port);
            }
            if (owner == null) {
                start(report, port);
                for (int attempt = 0; attempt < 25; attempt++) {
                    Thread.sleep(200);
                    if (report.toString().equals(ownerOf(port))) {
                        return url(port);
                    }
                }
                throw new IOException("Không mở được trang báo cáo");
            }
        }
        throw new IOException("Không còn cổng trống");
    }

    private static void start(Path report, int port) throws IOException {
        Path classes;
        try {
            classes = Path.of(ReportLink.class.getProtectionDomain().getCodeSource().getLocation().toURI());
        } catch (URISyntaxException e) {
            throw new IOException(e);
        }
        new ProcessBuilder(Path.of(System.getProperty("java.home"), "bin", "java").toString(),
                "-Xmx32m", "-cp", classes + File.pathSeparator + System.getProperty("java.class.path"),
                "ReportLink", report.toString(), String.valueOf(port))
                .directory(Path.of(System.getProperty("java.io.tmpdir")).toFile())
                .redirectOutput(ProcessBuilder.Redirect.DISCARD)
                .redirectError(ProcessBuilder.Redirect.DISCARD)
                .start();
    }

    private static String ownerOf(int port) {
        try {
            HttpURLConnection connection = (HttpURLConnection) URI.create(url(port) + "owner").toURL().openConnection();
            connection.setConnectTimeout(1000);
            connection.setReadTimeout(1000);
            connection.getResponseCode();
            String owner = connection.getHeaderField("X-Report-Folder");
            return owner == null ? "" : URLDecoder.decode(owner, StandardCharsets.UTF_8);
        } catch (ConnectException | SocketTimeoutException e) {
            return null;
        } catch (IOException e) {
            return "";
        }
    }

    private static String url(int port) {
        return "http://localhost:" + port + "/";
    }

    private static void respond(Path root, HttpExchange exchange) throws IOException {
        String path = exchange.getRequestURI().getPath();
        Path file = root.resolve(path.equals("/") ? "index.html" : path.substring(1)).normalize();
        boolean found = file.startsWith(root) && Files.isRegularFile(file);
        byte[] content = found ? Files.readAllBytes(file) : new byte[0];
        String type = URLConnection.guessContentTypeFromName(file.toString());
        if (path.endsWith(".css")) {
            type = "text/css";
        } else if (path.endsWith(".js")) {
            type = "text/javascript";
        }
        exchange.getResponseHeaders().set("Content-Type", type == null ? "application/octet-stream"
                : type.startsWith("text/") ? type + "; charset=utf-8" : type);
        exchange.getResponseHeaders().set("Cache-Control", "no-store");
        exchange.getResponseHeaders().set("X-Report-Folder", URLEncoder.encode(root.toString(), StandardCharsets.UTF_8));
        exchange.sendResponseHeaders(found ? 200 : 404, found && content.length > 0 ? content.length : -1);
        if (content.length > 0) {
            exchange.getResponseBody().write(content);
        }
        exchange.close();
    }
}
