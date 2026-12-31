(function () {
  'use strict';

  var INFO = window.THONG_TIN;
  var KNOWN_BUG = 'loi-he-thong';
  var ACTUAL = {
    200: 'Vẫn trả kết quả (200)', 201: 'Vẫn đặt được (201)', 400: 'Bị từ chối (400)', 403: 'Bị từ chối (403)',
    404: 'Báo không tìm thấy (404)', 409: 'Bị từ chối vì trùng lịch (409)', 500: 'Lỗi máy chủ (500)'
  };
  var NAMES = { pass: 'Pass', fail: 'Fail', skip: 'Chưa chạy' };

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) { node.className = cls; }
    if (text !== undefined) { node.textContent = text; }
    return node;
  }
  function all(root, selector) { return Array.prototype.slice.call(root.querySelectorAll(selector)); }
  function add(parent) {
    Array.prototype.slice.call(arguments, 1).forEach(function (child) { parent.appendChild(child); });
    return parent;
  }
  function unique(list) { return list.filter(function (x, i) { return list.indexOf(x) === i; }); }
  function lower(text) { return text.charAt(0).toLowerCase() + text.slice(1); }

  function classify(step, message) {
    var found;
    if (/Không gọi được/.test(message)) { return { kind: 'network' }; }
    if (/^kiểm tra status/.test(step)) {
      found = message.match(/but was:\s*"?(\d{3})/) || message.match(/Expecting actual:\s*"(\d{3})"/);
      if (found) { return { kind: 'status', code: found[1] }; }
    }
    found = message.match(/Expected size:\s*(\d+) but was:\s*(\d+)/);
    if (found && /\$\.bookings"/.test(step)) { return { kind: 'count', want: Number(found[1]), got: Number(found[2]) }; }
    if (found && /"\$\[\?\(@\.roomid==/.test(step)) { return { kind: 'busy', want: Number(found[1]) }; }
    if (/không có trường "\$\.bookings\[\*\]"/.test(step)) { return { kind: 'leak' }; }
    if (/không có trường "\$\.bookingid"/.test(step)) { return { kind: 'created' }; }
    if (/có trường "\$\.error"/.test(step)) { return { kind: 'silent' }; }
    if (/có trường "\$\.fieldErrors"/.test(step)) { return { kind: 'unnamed' }; }
    if (/errorMessage/.test(step)) { return { kind: 'internal', what: /SQL/.test(step) ? 'SQL' : 'tên class' }; }
    return { kind: 'other' };
  }

  function sentence(problems) {
    var of = function (kind) { return problems.filter(function (p) { return p.kind === kind; }); };
    var status = of('status')[0];
    var saved = of('count').filter(function (p) { return p.got > p.want; })[0];
    var text;
    if (of('network').length) { return 'Không kết nối được tới web'; }
    if (status) {
      text = ACTUAL[status.code] || 'Trả mã ' + status.code;
      if (saved && status.code !== '201') { return text + ' nhưng vẫn lưu booking'; }
      if (saved && saved.want > 0) { return text + '; phòng có ' + saved.got + ' booking'; }
      return of('leak').length ? text + ', kèm danh sách booking' : text;
    }
    if (saved) { return 'Báo từ chối nhưng vẫn lưu booking'; }
    if (of('silent').length) { return 'Có từ chối nhưng không kèm thông báo'; }
    if (of('unnamed').length) { return 'Có từ chối nhưng không nêu trường sai'; }
    if (of('busy').length) { return of('busy')[0].want ? 'Phòng không có trong danh sách bận' : 'Phòng đang trống nhưng bị báo bận'; }
    if (of('internal').length) {
      return 'Thông báo để lộ ' + unique(of('internal').map(function (p) { return p.what; })).join(' và ');
    }
    if (of('leak').length) { return 'Vẫn trả ra danh sách booking'; }
    if (of('created').length) { return 'Vẫn tạo booking'; }
    if (of('count').length) { return 'Phòng có ' + of('count')[0].got + ' booking thay vì ' + of('count')[0].want; }
    return 'Kết quả không giống mong đợi, xem minh chứng';
  }

  function stepText(node) {
    return Array.prototype.map.call(node.childNodes, function (n) {
      return n.nodeName === 'B' ? '"' + n.textContent + '"' : n.textContent;
    }).join('').trim();
  }

  function trace(root) {
    var exchanges = [];
    var problems = [];
    all(root, 'pre.tin').forEach(function (pre) {
      var text = pre.textContent.trim();
      var sent = text.match(/^>> (\S+) (\S+) (\{[^\n]*\})?\s*([\s\S]*)$/);
      var got = text.match(/^<< (\d{3})\s*([\s\S]*)$/);
      var last = exchanges[exchanges.length - 1];
      if (pre.classList.contains('do')) {
        problems.push(classify(stepText(pre.parentNode.querySelector('.dau + span')), text));
        if (last) { last.bad = true; }
      } else if (sent) {
        exchanges.push({ method: sent[1], path: sent[2], headers: sent[3] || '', body: sent[4].trim() });
      } else if (got && last) {
        last.status = got[1];
        last.reply = got[2].trim();
      }
    });
    return { exchanges: exchanges, problems: problems };
  }

  function evidence(run) {
    var list = run.exchanges;
    if (run.result !== 'fail') { return list; }
    var keep = [];
    list.forEach(function (x, i) {
      if (!x.bad) { return; }
      if (x.method === 'GET') {
        for (var k = i - 1; k >= 0; k -= 1) {
          if (list[k].method !== 'GET') { keep.push(list[k]); break; }
        }
      }
      keep.push(x);
    });
    return keep.length ? unique(keep) : list;
  }

  function exchangeBox(x) {
    var box = el('div', 'trao-doi');
    var accept = x.headers.match(/(?:Accept|Content-Type|Cookie)=[^,}]*/g) || [];
    accept = accept.filter(function (h) { return h !== 'Content-Type=application/json'; });
    add(box, el('span', 'ten-tin', 'Gửi đi'),
      el('pre', 'tin', x.method + ' ' + x.path + (accept.length ? '\n' + accept.join('\n') : '') + (x.body ? '\n' + x.body : '')));
    add(box, el('span', 'ten-tin', 'Web trả về'),
      el('pre', 'tin' + (x.bad ? ' do' : ''), x.status ? x.status + (x.reply ? '\n' + x.reply : ' (không kèm nội dung)') : 'Không có phản hồi'));
    return box;
  }

  function label(cells) {
    if (!cells.length) { return ''; }
    if (cells[0].name === 'trường hợp' || cells[0].name === 'api') { return cells[0].value; }
    return cells.filter(function (c) { return c.name !== 'lý do'; }).map(function (c) { return c.name + ': ' + c.value; }).join(', ');
  }

  function read(article) {
    var row = article.querySelector('.so-dong');
    var flow = trace(article.querySelector('.luong, .cac-buoc') || article);
    var hooks = all(article, '.hook').length;
    var result = article.dataset.kq;
    var actual = '';
    if (result === 'fail') {
      actual = flow.problems.length ? sentence(flow.problems) : hooks ? 'Test bị dừng giữa chừng' : 'Lỗi ở bước chuẩn bị hoặc dọn dữ liệu';
    }
    return {
      node: article, head: article.querySelector('h3').textContent.trim(), result: result,
      tags: all(article, '.tag').map(function (t) { return t.textContent; }),
      row: row ? Number(row.textContent) : -1, cells: [], exchanges: flow.exchanges, actual: actual,
      broken: result === 'fail' && (!flow.problems.length || flow.problems.some(function (p) { return p.kind === 'network'; }))
    };
  }

  function group(articles) {
    var map = {};
    var list = [];
    articles.map(read).forEach(function (run) {
      var g = map[run.head];
      if (!g) {
        g = map[run.head] = { head: run.head, number: parseInt(run.head, 10) || 0, runs: [], tags: run.tags };
        list.push(g);
      }
      g.runs.push(run);
    });
    list.forEach(function (g) {
      var rows = [];
      g.runs.forEach(function (r) {
        var found = all(r.node, '.du-lieu');
        if (found.length) { rows = found; }
      });
      g.runs.sort(function (a, b) { return a.row - b.row; });
      g.runs.forEach(function (r) {
        var data = rows[r.row];
        all(r.node, '.so-dong').forEach(function (n) { n.remove(); });
        if (!data) { return; }
        r.cells = all(data, 'div').map(function (d) {
          return { name: d.querySelector('dt').textContent, value: d.querySelector('dd').textContent };
        });
        r.data = data;
      });
      rows.forEach(function (n) { n.remove(); });
      g.runs.forEach(function (r) { if (r.data) { r.node.insertBefore(r.data, r.node.firstChild); } });
      var has = function (r) { return g.runs.some(function (x) { return x.result === r; }); };
      g.result = has('fail') ? 'fail' : has('pass') ? 'pass' : 'skip';
      g.bad = g.runs.filter(function (r) { return r.result === 'fail'; });
      g.known = g.tags.indexOf(KNOWN_BUG) >= 0 && !g.runs.some(function (r) { return r.broken; });
      g.name = g.head.replace(/^\d+\.\s*/, '');
      g.expected = INFO.mongDoi[g.number] || 'Xem trong file spec';
      g.actual = g.result === 'pass' ? 'Đúng như mong đợi'
        : g.result === 'skip' ? 'Chưa chạy'
        : unique(g.bad.map(function (r) { return r.actual; })).map(function (t, i) { return i ? lower(t) : t; }).join('; ');
      g.where = g.bad.length && g.bad.length < g.runs.length
        ? 'Fail ở ' + g.bad.length + '/' + g.runs.length + ' trường hợp: ' + g.bad.map(function (r) { return label(r.cells); }).join('; ')
        : '';
    });
    return list.sort(function (a, b) { return a.number - b.number; });
  }

  function badge(result) { return el('span', 'nhan ' + result, NAMES[result]); }

  function compare(g) {
    var box = el('dl', 'so-sanh');
    add(box, el('dt', '', 'Mong đợi'), el('dd', '', g.expected), el('dt', '', 'Thực tế'), el('dd', g.result, g.actual));
    if (g.where) { add(box, el('dt', '', ''), el('dd', 'mo', g.where)); }
    return box;
  }

  function moment(text) {
    var m = text.match(/^(\w{3}) (\d+), (\d+) at (\d+):(\d+)(am|pm)$/);
    if (!m) { return text; }
    var two = function (n) { return ('0' + n).slice(-2); };
    var month = 'JanFebMarAprMayJunJulAugSepOctNovDec'.indexOf(m[1]) / 3 + 1;
    var hour = Number(m[4]) % 12 + (m[6] === 'pm' ? 12 : 0);
    return two(m[2]) + '/' + two(month) + '/' + m[3] + ', ' + two(hour) + ':' + m[5];
  }

  function headRow(names) {
    var row = el('tr');
    names.forEach(function (n) {
      var th = el('th', '', n);
      th.scope = 'col';
      row.appendChild(th);
    });
    return add(el('thead'), row);
  }

  function frame() {
    var overview = document.querySelector('.report-overview');
    var chart = document.getElementById('pie-chart');
    var numbers = chart.dataset.results.split(',').map(Number);
    var planned = INFO.nhomApi.reduce(function (n, g) { return n + g.stt.length; }, 0);
    numbers[2] = Math.max(numbers[2], planned - numbers[0] - numbers[1]);
    var total = numbers[0] + numbers[1] + numbers[2];
    chart.dataset.results = numbers.join(',');
    chart.dataset.total = total;
    all(chart, 'title').forEach(function (t, i) { t.textContent = [NAMES.fail, NAMES.pass, NAMES.skip][i] + ': ' + numbers[i] + '/' + total; });
    all(overview, '.scenarios .value').forEach(function (v, i) { v.textContent = i ? numbers[i - 1] : total; });
    document.querySelector('.project').textContent = INFO.tieuDe;
    [['Người thực hiện', INFO.nguoiThucHien], ['Ngày chạy', moment(overview.dataset.luc)], ['Hệ thống', INFO.heThong],
      ['Công cụ', INFO.congCu], ['Tài liệu liên quan', INFO.taiLieu], ['Tỉ lệ Pass', Math.round(numbers[1] * 100 / total) + '%']].forEach(function (r) {
      overview.querySelector('.report_details ul').appendChild(add(el('li'), el('label', '', r[0]), el('span', '', r[1])));
    });
  }

  function advice(top, items, notRun, fresh) {
    var failed = items.filter(function (g) { return g.result === 'fail'; }).map(function (g) { return g.number; });
    var parts = INFO.deXuat.map(function (d) {
      return { name: d.ten, rows: d.muc.map(function (m) {
        return { stt: m.stt, bug: m.loi, fix: m.sua };
      }).filter(function (m) { return failed.indexOf(m.stt) >= 0; }) };
    });
    var ids = function (d) { return d.rows.map(function (m) { return m.stt; }).join(', '); };
    var verdict = parts[0].rows.length ? ['fail', 'Chưa nên cho phát hành', 'Còn ' + parts[0].rows.length + ' lỗi phải sửa trước: scenario ' + ids(parts[0]) + '.']
      : fresh.length ? ['skip', 'Chưa đủ căn cứ để kết luận', 'Có scenario Fail chưa rõ nguyên nhân, cần xem lại: ' + fresh.map(function (g) { return g.number; }).join(', ') + '.']
      : notRun ? ['skip', 'Chưa đủ căn cứ để kết luận', 'Còn ' + notRun + ' scenario chưa chạy.']
      : parts[1].rows.length ? ['skip', 'Chờ chốt nghiệp vụ rồi mới phát hành', 'Còn ' + parts[1].rows.length + ' điểm chưa chốt: scenario ' + ids(parts[1]) + '.']
      : ['pass', 'Có thể cho phát hành', failed.length ? 'Chỉ còn lỗi có thể sửa sau: scenario ' + failed.join(', ') + '.' : 'Tất cả scenario đều Pass.'];
    top.appendChild(el('h2', '', '2. Kết luận và đề xuất'));
    top.appendChild(add(el('div', 'ket-luan ' + verdict[0]), el('strong', '', verdict[1]), el('p', '', verdict[2])));
    parts.forEach(function (d) {
      if (!d.rows.length) { return; }
      var table = add(el('table', 'bang-api bang-de-xuat'), headRow(['Scenario', 'Web đang làm gì', 'Đề xuất']));
      var body = el('tbody');
      d.rows.forEach(function (m) { body.appendChild(add(el('tr'), el('td', '', String(m.stt)), el('td', '', m.bug), el('td', '', m.fix))); });
      add(top, el('h3', 'ten-nhom', d.name), add(el('div', 'cuon'), add(table, body)));
    });
    if (verdict[0] !== 'pass') {
      var needs = [];
      if (parts[0].rows.length) { needs.push('Scenario ' + ids(parts[0]) + ' đều Pass.'); }
      if (parts[1].rows.length) { needs.push('Có câu trả lời cho scenario ' + ids(parts[1]) + ', và web làm đúng theo câu trả lời đó.'); }
      needs.push('Chạy lại đủ ' + (items.length + notRun) + ' scenario, không có Fail nào ngoài nhóm "' + parts[2].name + '".');
      var list = el('ol', 'dieu-kien');
      needs.forEach(function (n) { list.appendChild(el('li', '', n)); });
      add(top, el('h3', 'ten-nhom', 'Điều kiện để phát hành'), list);
    }
    top.appendChild(el('p', 'mo', 'Đây là đề xuất của QC. Trưởng nhóm hoặc người phụ trách sản phẩm quyết định cuối cùng.'));
  }

  function index() {
    var items = [];
    var errors = [];
    all(document, '#nguon section').forEach(function (s) {
      group(all(s, 'article')).forEach(function (g) { g.link = s.dataset.link; items.push(g); });
      errors = errors.concat(all(s, ':scope > .loi-spec, :scope > .hook'));
    });
    items.sort(function (a, b) { return a.number - b.number; });
    var groups = INFO.nhomApi.map(function (n, i) {
      return { code: ('0' + (i + 1)).slice(-2), name: n.ten, api: n.api, total: n.stt.length,
        items: items.filter(function (g) { return n.stt.indexOf(g.number) >= 0; }) };
    });
    var rest = items.filter(function (g) { return !groups.some(function (n) { return n.items.indexOf(g) >= 0; }); });
    if (rest.length) { groups.push({ code: ('0' + (groups.length + 1)).slice(-2), name: 'Khác', api: '', total: rest.length, items: rest }); }
    var count = function (list, r) { return list.filter(function (g) { return g.result === r; }).length; };
    var top = document.getElementById('tong');
    errors.forEach(function (e) { top.appendChild(e.cloneNode(true)); });

    var state = { group: null, result: null, text: '' };
    top.appendChild(el('h2', '', '1. Kết quả theo API'));
    var table = add(el('table', 'bang-api'), headRow(['Nội dung', 'API', 'Tổng', 'Pass', 'Fail', 'Chưa chạy']));
    var body = el('tbody');
    var sum = [0, 0, 0, 0];
    groups.forEach(function (n) {
      var pass = count(n.items, 'pass');
      var fail = count(n.items, 'fail');
      var numbers = [n.total, pass, fail, n.total - pass - fail];
      var row = el('tr');
      var open = el('button', '', n.code + '  ' + n.name);
      open.type = 'button';
      open.addEventListener('click', function () {
        state.group = n;
        state.result = null;
        draw();
        document.getElementById('muc-2').scrollIntoView();
      });
      add(row, add(el('td'), open), el('td', '', n.api));
      numbers.forEach(function (v, i) {
        sum[i] += v;
        row.appendChild(el('td', 'so' + (i === 2 && v ? ' co-loi' : ''), String(v)));
      });
      body.appendChild(row);
    });
    var total = el('tr');
    add(total, el('td', '', 'Tổng'), el('td'));
    sum.forEach(function (v, i) { total.appendChild(el('td', 'so' + (i === 2 && v ? ' co-loi' : ''), String(v))); });
    add(table, body, add(el('tfoot'), total));
    top.appendChild(add(el('div', 'cuon'), table));

    var runs = [].concat.apply([], items.map(function (g) { return g.runs; }));
    var fresh = items.filter(function (g) { return g.result === 'fail' && !g.known; });
    top.appendChild(el('p', 'mo', 'Bảng đếm theo scenario. Một scenario có thể thử nhiều dữ liệu nên tổng cộng có ' + runs.length +
      ' lượt chạy: ' + count(runs, 'pass') + ' Pass, ' + count(runs, 'fail') + ' Fail. Một lượt Fail thì cả scenario tính là Fail.'));
    if (sum[2]) {
      top.appendChild(el('p', fresh.length ? 'canh-bao' : 'mo', fresh.length
        ? 'Cần xem lại, chưa có trong danh sách lỗi đã biết: ' + fresh.map(function (g) { return g.number; }).join(', ') + '.'
        : 'Cả ' + sum[2] + ' scenario Fail đều là lỗi của web đã ghi nhận từ trước.'));
    }

    advice(top, items, sum[3], fresh);

    var list = document.getElementById('ds');
    var title = el('h2', '', '3. Chi tiết và minh chứng');
    title.id = 'muc-2';
    var tools = el('div', 'loc');
    var buttons = [['fail', 'Fail (' + sum[2] + ')'], ['pass', 'Pass (' + sum[1] + ')'], [null, 'Tất cả (' + items.length + ')']].map(function (b) {
      var button = el('button', '', b[1]);
      button.type = 'button';
      button.addEventListener('click', function () { state.result = b[0]; state.group = null; draw(); });
      tools.appendChild(button);
      return { node: button, value: b[0] };
    });
    var search = el('input');
    search.type = 'search';
    search.placeholder = 'Tìm theo số hoặc tên';
    search.setAttribute('aria-label', 'Tìm scenario theo số hoặc tên');
    search.addEventListener('input', function () { state.text = search.value.trim().toLowerCase(); draw(); });
    tools.appendChild(search);
    list.parentNode.insertBefore(title, list);
    list.parentNode.insertBefore(tools, list);

    function proof(g) {
      var box = el('details', 'minh-chung');
      box.appendChild(el('summary', '', 'Xem minh chứng'));
      box.addEventListener('toggle', function () {
        if (!box.open || box.children.length > 1) { return; }
        g.bad.concat(g.runs.filter(function (r) { return r.result !== 'fail'; })).forEach(function (r) {
          var one = el('details', 'luot');
          one.open = r.result === 'fail' || g.runs.length === 1;
          one.appendChild(add(el('summary'), badge(r.result), document.createTextNode(' ' + (label(r.cells) || 'Dữ liệu gửi và nhận') + (r.actual ? ': ' + lower(r.actual) : ''))));
          evidence(r).forEach(function (x) { one.appendChild(exchangeBox(x)); });
          box.appendChild(one);
        });
        var more = el('a', '', 'Xem từng bước kiểm tra');
        more.href = g.link + '#' + g.number;
        box.appendChild(more);
      });
      return box;
    }

    function draw() {
      buttons.forEach(function (b) { b.node.setAttribute('aria-pressed', String(!state.group && b.value === state.result)); });
      list.textContent = '';
      groups.forEach(function (n) {
        if (state.group && state.group !== n) { return; }
        var shown = n.items.filter(function (g) {
          return (!state.result || g.result === state.result) && (!state.text || g.head.toLowerCase().indexOf(state.text) >= 0);
        });
        if (!shown.length) { return; }
        var box = el('section', 'nhom');
        box.appendChild(add(el('h3', '', n.code + '  ' + n.name), el('span', 'mo', n.api)));
        shown.forEach(function (g) {
          var item = el('article', 'muc ' + g.result);
          item.appendChild(add(el('div', 'dau-muc'), badge(g.result), el('strong', '', g.number + '. ' + g.name)));
          add(item, compare(g), proof(g));
          box.appendChild(item);
        });
        list.appendChild(box);
      });
      if (!list.children.length) { list.appendChild(el('p', 'mo', 'Không có scenario nào khớp.')); }
    }
    state.result = sum[2] ? 'fail' : null;
    draw();
    document.addEventListener('click', function (e) {
      var part = e.target.closest('#pie-chart path.shadow, .scenario-stats, .total-scenarios');
      if (!part) { return; }
      e.stopPropagation();
      state.group = null;
      state.result = { failed: 'fail', passed: 'pass', skipped: 'skip' }[part.dataset.status] || null;
      draw();
      title.scrollIntoView();
    }, true);
  }

  function spec() {
    var box = document.getElementById('ds-spec');
    var items = group(all(box, 'article'));
    var intro = document.querySelector('.gioi-thieu');
    var notes = intro.querySelector('ul');
    if (notes) { intro.appendChild(add(el('details', 'phu'), el('summary', '', 'Giải thích các từ dùng trong trang này'), notes)); }
    box.textContent = '';
    items.forEach(function (g) {
      var card = el('details', 'the ' + g.result);
      card.id = String(g.number);
      card.open = g.result === 'fail';
      card.appendChild(add(el('summary'), badge(g.result), el('h2', '', g.head)));
      var about = g.runs[0].node.querySelector('.cac-buoc > li');
      if (about && about.className === 'chang') { card.appendChild(el('p', 'mo-ta', about.textContent)); }
      card.appendChild(compare(g));
      var stage = el('div');
      var tabs = el('div', 'chon');
      var show = function (k) {
        stage.textContent = '';
        stage.appendChild(g.runs[k].node);
        all(tabs, 'button').forEach(function (b, n) { b.setAttribute('aria-pressed', String(n === k)); });
      };
      g.runs.forEach(function (r) {
        var head = r.node.querySelector('.cac-buoc > li');
        if (head && head.className === 'chang') { head.remove(); }
        all(r.node, '.chang').forEach(function (n) { if (!n.textContent.trim()) { n.remove(); } });
        all(r.node, 'h3, .tag, .ds-loi').forEach(function (n) { n.remove(); });
        all(r.node, '.buoc').forEach(function (b) {
          var detail = b.querySelector('.kt');
          if (!detail) { return; }
          var flow = trace(detail);
          if (flow.problems.length) { detail.parentNode.insertBefore(el('p', 'vi-sao', 'Thực tế: ' + lower(sentence(flow.problems)) + '.'), detail); }
          var raw = el('div', 'kt');
          flow.exchanges.forEach(function (x) { raw.appendChild(exchangeBox(x)); });
          detail.parentNode.replaceChild(raw, detail);
        });
        all(r.node, '.phu').forEach(function (d) { if (d.querySelector('.buoc.fail')) { d.open = true; } });
        var retried = Number(r.node.dataset.lai);
        if (retried > 1) { r.node.insertBefore(el('p', 'mo', 'Test đã tự chạy lại, tổng cộng ' + retried + ' lần.'), r.node.firstChild); }
      });
      if (g.runs.length > 1) {
        card.appendChild(el('p', 'mo', 'Có ' + g.runs.length + ' trường hợp dữ liệu. Bấm để xem từng trường hợp:'));
        g.runs.forEach(function (r, k) {
          var b = el('button', r.result, label(r.cells));
          b.type = 'button';
          b.addEventListener('click', function () { show(k); });
          tabs.appendChild(b);
        });
        card.appendChild(tabs);
      }
      card.appendChild(stage);
      var more = el('button', 'xem-kt', 'Hiện dữ liệu gửi và nhận');
      more.type = 'button';
      more.addEventListener('click', function () {
        more.textContent = card.classList.toggle('mo-kt') ? 'Ẩn dữ liệu gửi và nhận' : 'Hiện dữ liệu gửi và nhận';
      });
      card.appendChild(more);
      show(Math.max(0, g.runs.indexOf(g.bad[0])));
      box.appendChild(card);
    });
    var target = document.getElementById(location.hash.slice(1));
    if (target) { target.open = true; target.scrollIntoView(); }
  }

  frame();
  if (document.getElementById('nguon')) { index(); }
  if (document.getElementById('ds-spec')) { spec(); }
}());
