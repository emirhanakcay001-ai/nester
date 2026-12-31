"""Colab kuyruk işçisi: komutlar sırayla başlıyor mu, koşut sayısına uyuluyor mu, günlük ve çıkış kodları doğru mu? (yerelde, ağ yok)"""
import importlib.util
import subprocess
import sys
import time
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("colab_arac", Path(__file__).parents[1] / "tools" / "colab.py")
cb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cb)


def _wait(path: Path, n: int, limit: float = 30.0) -> str:
    t0 = time.time()
    while time.time() - t0 < limit:
        text = path.read_text() if path.exists() else ""
        if text.count("CIKIS") >= n:
            return text
        time.sleep(0.2)
    raise AssertionError(f"{n} komut {limit} sn içinde bitmedi: {path.read_text() if path.exists() else 'günlük yok'}")


def test_worker_runs_queue_in_order_with_exit_codes(tmp_path):
    (tmp_path / "sira.txt").write_text("echo bir\nexit 3\necho uc\n")
    w = subprocess.Popen([sys.executable, "-c", cb.worker_code(str(tmp_path))])
    try:
        log = _wait(tmp_path / "kosu.log", 3)
    finally:
        w.kill()
        w.wait(timeout=10)
    lines = [l for l in log.splitlines() if l.startswith((">>> ", "CIKIS")) or l in ("bir", "uc")]
    assert lines == [">>> echo bir", "bir", "CIKIS 0", ">>> exit 3", "CIKIS 3", ">>> echo uc", "uc", "CIKIS 0"]  # koşut 1: sıra bozulmaz
    assert (tmp_path / "baslayan.txt").read_text() == "3"


def test_worker_runs_several_commands_at_once_when_asked(tmp_path):
    (tmp_path / "kosut.txt").write_text("3")
    (tmp_path / "sira.txt").write_text("".join(f"date +%s.%N > t{i}a; sleep 1.5; date +%s.%N > t{i}b\n" for i in range(3)))
    w = subprocess.Popen([sys.executable, "-c", cb.worker_code(str(tmp_path))])
    try:
        log = _wait(tmp_path / "kosu.log", 3)
    finally:
        w.kill()
        w.wait(timeout=10)
    start = [float((tmp_path / f"t{i}a").read_text()) for i in range(3)]
    end = [float((tmp_path / f"t{i}b").read_text()) for i in range(3)]
    assert max(start) < min(end)  # üçü de, biri bitmeden başlamış: yan yana koştular
    assert log.count("CIKIS 0") == 3 and sorted(p.name for p in (tmp_path / "gunluk").iterdir()) == ["0.log", "1.log", "2.log"]


def test_new_lines_are_picked_up_and_started_count_is_kept(tmp_path):
    (tmp_path / "sira.txt").write_text("echo ilk\n")
    w = subprocess.Popen([sys.executable, "-c", cb.worker_code(str(tmp_path))])
    try:
        _wait(tmp_path / "kosu.log", 1)
        with open(tmp_path / "sira.txt", "a") as f:
            f.write("echo sonradan\n")
        log = _wait(tmp_path / "kosu.log", 2)
    finally:
        w.kill()
        w.wait(timeout=10)
    assert "sonradan" in log and (tmp_path / "baslayan.txt").read_text() == "2"


def test_poll_counts_finished_commands_even_before_the_first_log_exists(tmp_path, capsys):
    """25 Aralık: ilk komut bitmeden kosu.log yoktu; eski sayaç tek sayı döndürdü ve bekçi 'makineye ulaşılamadı' diye durdu."""
    import pytest

    (tmp_path / "sira.txt").write_text("echo bir\necho iki\n\necho uc\n")
    exec(cb.poll_code(str(tmp_path)), {})
    assert cb.parse_poll(capsys.readouterr().out) == (0, 3)  # günlük yok: biten 0; boş satır sayılmaz
    (tmp_path / "kosu.log").write_text(">>> echo bir\nbir\nCIKIS 0\n>>> echo iki\nCIKIS 1\nsatır içinde CIKIS sayılmaz\n")
    exec(cb.poll_code(str(tmp_path)), {})
    assert cb.parse_poll("gürültü\n" + capsys.readouterr().out) == (2, 3)
    (tmp_path / "sira.txt").unlink()
    exec(cb.poll_code(str(tmp_path)), {})
    assert cb.parse_poll(capsys.readouterr().out) == (2, 0)
    with pytest.raises(ValueError):
        cb.parse_poll("SAY bir iki")


def test_queue_code_replaces_only_the_part_that_has_not_started(tmp_path, capsys):
    (tmp_path / "sira.txt").write_text("echo bir\necho iki\necho uc\n")
    (tmp_path / "baslayan.txt").write_text("2")
    exec(cb.queue_code(["echo yeni 'tırnaklı'", "echo son"], str(tmp_path)), {})
    assert (tmp_path / "sira.txt").read_text() == "echo bir\necho iki\necho yeni 'tırnaklı'\necho son\n" and "KUYRUK 2 2" in capsys.readouterr().out
    exec(cb.queue_code([], str(tmp_path)), {})  # boş liste: başlamamış kısım silinir
    assert (tmp_path / "sira.txt").read_text() == "echo bir\necho iki\n"
    fresh = tmp_path / "yeni"
    fresh.mkdir()
    exec(cb.queue_code(["echo ilk"], str(fresh)), {})  # yeni makine: hiçbir dosya yok
    assert (fresh / "sira.txt").read_text() == "echo ilk\n"


def test_result_files_chunks_and_pack(tmp_path, monkeypatch):
    import tarfile

    import pytest

    root = tmp_path / "proje"
    (root / "results" / "dev" / "x" / "figures").mkdir(parents=True)
    for name, size in (("a.json", 10), ("a.npz", 700), ("b.json", 10), ("b.npz", 600), ("a.tmp.npz", 5), ("doz_ozet.json", 5000), ("_esdeger.json", 50), ("doz.md", 30), ("onarim_ozet.json", 9),
                       ("kilitli_sinama.json", 9), ("_baslatma.json", 9)):
        (root / "results" / "dev" / "x" / name).write_bytes(b"0" * size)
    (root / "results" / "dev" / "x" / "figures" / "f.png").write_bytes(b"0")
    (root / "nester").mkdir()
    monkeypatch.setattr(cb, "ROOT", root)
    files = cb.result_files(["results/dev/x"])
    assert [f.name for f in files] == ["a.json", "a.npz", "b.json", "b.npz"]  # türetilmiş dosyalar, görseller, yarım dosyalar gitmez
    cell = root / "results" / "dev" / "x" / "model__gorev"  # sınama takımının hücresi: durum dosyaları "_" ile başlar ama türetilmiş değildir, gitmelidir
    cell.mkdir()
    for name in ("_session.json", "_base.npz", "lora__s100.json"):
        (cell / name).write_bytes(b"0")
    assert sorted(f.name for f in cb.result_files(["results/dev/x"]) if f.parent == cell) == ["_base.npz", "_session.json", "lora__s100.json"]
    for name in ("_session.json", "_base.npz", "lora__s100.json"):
        (cell / name).unlink()
    cell.rmdir()
    parts = cb.chunks(files, limit=1000)
    assert [[f.name for f in c] for c in parts] == [["a.json", "a.npz", "b.json"], ["b.npz"]] and cb.chunks([], 10) == []
    assert [[f.name for f in c] for c in cb.chunks(files, limit=5)] == [["a.json"], ["a.npz"], ["b.json"], ["b.npz"]]  # tek dosya sınırı aşsa da tek başına gider
    names = cb.pack_results(parts[0], tmp_path / "r.tgz")
    assert names == ["results/dev/x/a.json", "results/dev/x/a.npz", "results/dev/x/b.json"]
    with tarfile.open(tmp_path / "r.tgz") as tf:
        assert sorted(tf.getnames()) == names
    with pytest.raises(SystemExit):
        cb.result_files(["nester"])


def test_head_stub_makes_git_report_the_uploaded_commit(tmp_path):
    """Uzak makinede sürüm geçmişi yok; en küçük .git klasörü 'git rev-parse HEAD' sorusuna yüklenen kodun sürümüyle cevap verdirir (bildirim bunu yazar)."""
    import pytest

    a, b = "0123456789abcdef0123456789abcdef01234567", "f" * 40
    out = subprocess.run([sys.executable, "-c", cb.head_code(a, str(tmp_path))], capture_output=True, text=True, check=True).stdout
    assert out.strip() == f"KAYIT {a}"
    ask = lambda: subprocess.run(["git", "rev-parse", "HEAD"], cwd=tmp_path, capture_output=True, text=True).stdout.strip()
    assert ask() == a
    subprocess.run([sys.executable, "-c", cb.head_code(b, str(tmp_path))], check=True, capture_output=True)  # ikinci bildirim öncekinin yerine geçer
    assert ask() == b and not (tmp_path / ".git" / "HEAD.tmp").exists()
    for bad in ("", "HEAD", "0123", a + "'; import os"):
        with pytest.raises(ValueError):
            cb.head_code(bad, str(tmp_path))


class _Fake:
    """Ağ yerine geçen sahte CLI: ``usage`` açık makine sayısını, ``new`` sıradaki yanıtı verir; çağrıları kaydeder."""

    def __init__(self, open_: int, new: list[str], card: str = "NVIDIA A100-SXM4-40GB, 40960 MiB", queue: str = "SAY 0 0", foreign: int = 0, unreadable: int = 0):
        self.open, self.new, self.card, self.queue = open_, list(new), card, queue
        self.foreign, self.unreadable = foreign, unreadable  # başkasının oturumunun kaç yoklama süreceği; hesabın kaç kez okunamayacağı
        self.calls: list[str] = []
        self.asked: list[tuple] = []
        self.slept: list[float] = []
        self.spawned: list[list[str]] = []

    def cli(self, *args, stdin=None, timeout=300):
        self.calls.append(args[0])
        if args[0] == "new":
            self.asked.append(args[1:])
        if args[0] == "usage":
            if self.unreadable:
                self.unreadable -= 1
                raise SystemExit("colab usage: 40 sn içinde yanıt yok")
            if self.foreign:
                self.foreign -= 1
                return "Current balance: 32.51 compute units\nUsage rate: 0.26/hr\nActive assignments: 1\n"
            return f"Current balance: 32.51 compute units\nUsage rate: 0.00/hr\nActive assignments: {self.open}\n"
        if args[0] == "new":
            r = self.new.pop(0)
            if r != "ok":
                raise SystemExit(f"colab new başarısız: [colab] Creating session 'nester'...\n[colab] Backend returned {r}")
            self.open = 1
            return "ok"
        if args[0] == "stop":
            self.open = 0
            return "[colab] Session 'nester' stopped\n"
        raise AssertionError(args)

    def install(self, monkeypatch):
        monkeypatch.setattr(cb, "cli", self.cli)
        monkeypatch.setattr(cb, "setup", lambda: self.calls.append("setup"))
        monkeypatch.setattr(cb, "gpu_name", lambda: self.card)
        monkeypatch.setattr(cb, "remote", self.remote)
        return self

    def remote(self, code, timeout=120):
        self.calls.append("exec")
        if not self.open:  # bu aracın oturumu yok: hesaptaki açık oturum başkasınındır
            raise SystemExit("colab exec başarısız: [colab] Session 'nester' not found.")
        if self.queue == "sessiz":
            raise SystemExit("colab exec: 60 sn içinde yanıt yok")
        return self.queue

    def spawn(self, cmd, **kw):
        self.spawned.append(cmd)


BUSY = "HTTP 503 while allocating A100. If this is a newly entitled account, open the site once. Otherwise, capacity may be unavailable."


def test_wait_for_retries_until_the_card_is_given(monkeypatch, capsys):
    f = _Fake(0, [BUSY, BUSY, "ok"]).install(monkeypatch)
    assert cb.wait_for("A100", 5, 300, sleep=f.slept.append, spawn=f.spawn) == (3, "NVIDIA A100-SXM4-40GB, 40960 MiB")
    assert f.slept == [300, 300] and f.calls.count("new") == 3 and f.calls.count("setup") == 1  # iki bekleme, üçüncüde makine; bir kez hazırlık
    assert f.spawned == []  # emniyet istenmedi
    out = capsys.readouterr().out.splitlines()
    assert len(out) == 2 and all("HTTP 503 while allocating A100." in x for x in out) and "deneme 1/5" in out[0]


def test_wait_for_does_not_ask_for_a_second_machine(monkeypatch):
    f = _Fake(1, []).install(monkeypatch)  # makine zaten açık: yenisi istenmez, yalnız hazırlanır
    assert cb.wait_for("A100", 3, 300, guard=25, sleep=f.slept.append, spawn=f.spawn)[0] == 0  # hiç istek yapılmadı
    assert "new" not in f.calls and f.calls.count("setup") == 1 and f.slept == []
    assert len(f.spawned) == 1 and f.spawned[0][-3:] == ["emniyet", "--dakika", "25"]  # hazır makinenin başına boşta kapatan bekçi kondu


def test_wait_for_gives_up_without_opening_a_machine(monkeypatch):
    f = _Fake(0, [BUSY, BUSY]).install(monkeypatch)
    with pytest.raises(SystemExit, match="2 denemede A100 verilmedi; makine açılmadı"):
        cb.wait_for("A100", 2, 300, guard=25, sleep=f.slept.append, spawn=f.spawn)
    assert f.slept == [300] and "setup" not in f.calls and f.spawned == []  # son denemeden sonra beklenmez; makine yok, bekçi de yok


def test_wait_for_notices_a_machine_opened_by_a_request_that_timed_out(monkeypatch):
    f = _Fake(0, []).install(monkeypatch)

    def cli(*args, stdin=None, timeout=300):
        if args[0] == "new":  # istek yanıtsız kaldı ama arka uç makineyi açtı
            f.open = 1
            raise SystemExit("colab new: 300 sn içinde yanıt yok")
        return f.cli(*args)

    monkeypatch.setattr(cb, "cli", cli)
    assert cb.wait_for("A100", 1, 300, sleep=f.slept.append, spawn=f.spawn) == (1, "NVIDIA A100-SXM4-40GB, 40960 MiB")
    assert f.calls.count("setup") == 1


def test_wait_for_refuses_another_card_but_still_starts_the_guard(monkeypatch):
    f = _Fake(1, [], card="Tesla T4, 15360 MiB").install(monkeypatch)
    with pytest.raises(SystemExit, match="istenen A100"):
        cb.wait_for("A100", 3, 300, guard=25, sleep=f.slept.append, spawn=f.spawn)
    assert len(f.spawned) == 1  # makine açık kaldı: başına geçen olmazsa bekçi kapatır
    g = _Fake(1, [], card="").install(monkeypatch)  # kart okunamadıysa da "A100" denmez
    with pytest.raises(SystemExit, match="istenen A100"):
        cb.wait_for("A100", 3, 300, sleep=g.slept.append, spawn=g.spawn)
    h = _Fake(1, [], card="NVIDIA RTX PRO 6000, 97887 MiB").install(monkeypatch)  # adı bilinmeyen kart (G4) denetlenmez, adı döner
    assert cb.wait_for("G4", 3, 300, sleep=h.slept.append, spawn=h.spawn) == (0, "NVIDIA RTX PRO 6000, 97887 MiB")


def test_ready_retries_setup_and_reports_a_machine_left_running(monkeypatch):
    f = _Fake(1, []).install(monkeypatch)
    left = [SystemExit("colab exec başarısız: kernel not ready"), None]
    monkeypatch.setattr(cb, "setup", lambda: (_ for _ in ()).throw(left.pop(0)) if left[0] else left.pop(0))
    assert cb.ready("A100", sleep=f.slept.append).startswith("NVIDIA A100") and f.slept == [60]
    monkeypatch.setattr(cb, "setup", lambda: (_ for _ in ()).throw(SystemExit("colab exec başarısız: kernel not ready")))
    with pytest.raises(SystemExit, match="makine açık ama hazırlanamadı"):
        cb.ready("A100", sleep=f.slept.append)


def test_idle_guard_closes_only_a_machine_with_an_empty_queue(monkeypatch):
    f = _Fake(1, []).install(monkeypatch)
    assert cb.idle_guard(25, sleep=f.slept.append).startswith("makine boşta kaldı") and f.open == 0 and f.slept == [1500]
    g = _Fake(1, [], queue="SAY 2 9").install(monkeypatch)  # kuyrukta iş var: dokunmaz
    assert cb.idle_guard(25, sleep=g.slept.append) == "kuyrukta 9 komut var; kapatılmadı" and g.open == 1 and "stop" not in g.calls
    h = _Fake(1, [], queue="sessiz").install(monkeypatch)  # yanıt yok (başka bir komutla meşgul olabilir): dokunmaz
    assert cb.idle_guard(25, sleep=h.slept.append) == "makine yanıt vermedi; kapatılmadı" and h.open == 1 and h.calls.count("exec") == 3


def test_run_blocks_queues_block_by_block_and_waits_between(monkeypatch):
    seen: list[str] = []

    def remote(code, timeout=120):
        seen.append("koşut " + code.split("write('")[1].split("'")[0] if "kosut.txt" in code else "ekle")
        return ""

    monkeypatch.setattr(cb, "remote", remote)
    monkeypatch.setattr(cb, "watch", lambda n, close, every=600: seen.append(f"bekle {n} {close}"))
    cmds = [f"python x.py {i}" for i in range(7)]
    assert cb.run_blocks(cmds, "4:3,2:2,1:1", done=15) == 22  # sayaç önceki 15 komutun üstüne biner
    assert seen == ["koşut 3", *["ekle"] * 4, "bekle 19 False", "koşut 2", "ekle", "ekle", "bekle 21 False", "koşut 1", "ekle", "bekle 22 False"]
    seen.clear()
    for bad in ("4:3,2:2", "7:0", "7", "8:1"):  # komut sayısıyla uyuşmayan ya da bozuk bölük tarifi: makineye hiçbir şey gitmeden durur
        with pytest.raises((SystemExit, ValueError)):
            cb.run_blocks(cmds, bad)
    assert seen == []


def test_run_blocks_sends_the_exact_command_line(monkeypatch):
    import base64

    codes: list[str] = []
    monkeypatch.setattr(cb, "remote", lambda code, timeout=120: codes.append(code) or "")
    monkeypatch.setattr(cb, "watch", lambda n, close, every=600: None)
    line = "NESTER_BELIRLI=1 CUBLAS_WORKSPACE_CONFIG=:4096:8 python experiments/k7_doz.py --model Qwen/Qwen2.5-0.5B --panel-tasks es_number,es_gender --evre ongoru"
    cb.run_blocks([line], "1:1")
    sent = base64.b64decode(codes[1].split("b64decode('")[1].split("'")[0]).decode()
    assert sent == line + "\n" and "sira.txt', 'ab'" in codes[1]  # satır olduğu gibi, sıranın sonuna eklenir


QUOTA = "You may not have quota or entitlement for this accelerator on your account. Try a different one (e.g. --gpu T4) or omit --gpu/--tpu for a CPU runtime."


def test_options_are_parsed_and_bad_ones_are_refused():
    assert cb.parse_options("A100:yuksek, A100,H100") == [("A100", True), ("A100", False), ("H100", False)]
    for bad in ("", "A100:buyuk", "A100,,H100"):
        with pytest.raises(SystemExit, match="seçenek anlaşılmadı"):
            cb.parse_options(bad)


def test_wait_any_cycles_through_the_options_and_stops_at_the_first_one_given(monkeypatch, capsys):
    f = _Fake(0, [BUSY, BUSY, QUOTA, "ok"]).install(monkeypatch)
    opts = [("A100", True), ("A100", False), ("H100", True)]
    n, name, got = cb.wait_any(opts, 9, 5, sleep=f.slept.append, spawn=f.spawn)
    assert (n, got) == (4, ("A100", True)) and "A100" in name and f.slept == [5, 5, 5]
    assert f.asked == [("-s", cb.NAME, "--gpu", "A100", "--high-mem"), ("-s", cb.NAME, "--gpu", "A100"), ("-s", cb.NAME, "--gpu", "H100", "--high-mem"),
                       ("-s", cb.NAME, "--gpu", "A100", "--high-mem")]
    out = capsys.readouterr().out
    assert "deneme 1/9" in out and "[A100 yüksek bellek]: HTTP 503" in out and "[A100]: HTTP 503" in out and "[H100 yüksek bellek]:" in out and "quota or entitlement" in out


def test_wait_any_checks_the_card_of_the_option_that_was_given(monkeypatch):
    f = _Fake(0, [BUSY, "ok"], card="NVIDIA H100 80GB HBM3, 81559 MiB").install(monkeypatch)
    n, name, got = cb.wait_any([("A100", False), ("H100", False)], 4, 1, sleep=f.slept.append, spawn=f.spawn)
    assert (n, got) == (2, ("H100", False)) and name.startswith("NVIDIA H100")
    g = _Fake(0, ["ok"], card="Tesla T4, 15360 MiB").install(monkeypatch)  # A100 istendi, başka kart geldi: kabul edilmez, bekçi yine kurulur
    with pytest.raises(SystemExit, match="istenen A100"):
        cb.wait_any([("A100", True), ("H100", False)], 3, 1, guard=7, sleep=g.slept.append, spawn=g.spawn)
    assert len(g.spawned) == 1


def test_wait_any_accepts_an_open_machine_only_if_its_card_is_one_of_the_options(monkeypatch):
    f = _Fake(1, [], card="NVIDIA H100 80GB HBM3, 81559 MiB").install(monkeypatch)
    assert cb.wait_any([("A100", True), ("H100", False)], 3, 1, sleep=f.slept.append, spawn=f.spawn) == (0, "NVIDIA H100 80GB HBM3, 81559 MiB", None) and "new" not in f.calls
    g = _Fake(1, [], card="Tesla T4, 15360 MiB").install(monkeypatch)
    with pytest.raises(SystemExit, match="istenen A100 ya da H100"):
        cb.wait_any([("A100", True), ("H100", False)], 3, 1, sleep=g.slept.append, spawn=g.spawn)
    with pytest.raises(SystemExit, match="en az bir seçenek"):
        cb.wait_any([], 3, 1)


def test_wait_any_waits_out_a_session_opened_by_someone_else_without_touching_it(monkeypatch, capsys):
    f = _Fake(0, [BUSY, "ok"], card="NVIDIA H100 80GB HBM3, 81559 MiB", foreign=3).install(monkeypatch)  # tarayıcıda açılmış bir oturum üç yoklama boyunca açık
    n, name, got = cb.wait_any([("A100", True), ("H100", False)], 5, 5, guard=9, sleep=f.slept.append, spawn=f.spawn)
    assert (n, got) == (2, ("H100", False)) and f.slept == [60, 60, 60, 5]  # beklerken dakikada bir bakar; bekleyiş deneme sayısından düşmez
    assert "stop" not in f.calls and f.calls.count("new") == 2 and len(f.spawned) == 1  # başkasının oturumu kapatılmaz; bekçi yalnız kendi makinesi için kurulur
    out = capsys.readouterr().out
    assert out.count("bu araçla açılmamış bir oturum açık") == 1 and "deneme 1/5" in out and "deneme 2/5" not in out


def test_wait_any_survives_a_moment_when_the_account_cannot_be_read(monkeypatch):
    f = _Fake(0, ["ok"], unreadable=2).install(monkeypatch)
    assert cb.wait_any([("A100", False)], 3, 5, sleep=f.slept.append, spawn=f.spawn)[0] == 1 and f.slept == [30, 30]
    g = _Fake(0, ["ok"], unreadable=25).install(monkeypatch)
    with pytest.raises(SystemExit, match="20 kez okunamadı"):
        cb.wait_any([("A100", False)], 3, 5, sleep=g.slept.append, spawn=g.spawn)
    assert "new" not in g.calls


def test_a_session_of_this_tool_that_does_not_answer_yet_is_still_its_own(monkeypatch):
    f = _Fake(1, [], queue="sessiz").install(monkeypatch)  # açık ama çekirdek henüz yanıt vermiyor: başkasının sayılmaz, yenisi istenmez
    assert cb.mine() is True
    f.open = 0
    assert cb.mine() is False
