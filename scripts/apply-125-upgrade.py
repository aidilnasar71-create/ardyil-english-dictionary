#!/usr/bin/env python3
"""Inject the ARDYIL 125.0 offline learning cockpit into the packaged dashboard."""
from pathlib import Path
import re
import sys

STYLE = r'''<style id="ardyil125-learning-cockpit-style">
#ardyil125LearningCockpit{
  margin:16px 0 22px;padding:18px;border:1px solid var(--line,#e6e2ed);
  border-radius:24px;background:linear-gradient(145deg,var(--paper,#fff),var(--bg,#f7f6fb));
  color:var(--ink,#252238);box-shadow:var(--shadow,0 10px 28px rgba(30,24,50,.07));
  overflow:hidden
}
#ardyil125LearningCockpit *{box-sizing:border-box}
#ardyil125LearningCockpit .v125-head{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
#ardyil125LearningCockpit .v125-kicker{display:block;font-size:10px;line-height:1.5;font-weight:950;letter-spacing:.14em;color:var(--accent,#735bd6)}
#ardyil125LearningCockpit h2{margin:7px 0 5px;font-size:clamp(20px,4vw,25px);line-height:1.2;letter-spacing:-.035em;color:var(--ink,#252238)}
#ardyil125LearningCockpit .v125-intro{margin:0;color:var(--muted,#777386);font-size:12px;line-height:1.65;max-width:520px}
#ardyil125LearningCockpit .v125-offline{flex:0 0 auto;padding:7px 10px;border:1px solid var(--line,#e6e2ed);border-radius:99px;color:var(--accent,#735bd6);background:var(--accent-soft,rgba(115,91,214,.1));font-size:9px;font-weight:950;letter-spacing:.08em}
#ardyil125LearningCockpit .v125-stats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;margin:16px 0 13px}
#ardyil125LearningCockpit .v125-stat{min-width:0;padding:13px;border:1px solid var(--line,#e6e2ed);border-radius:17px;background:var(--bg,#f7f6fb)}
#ardyil125LearningCockpit .v125-stat-label{display:block;color:var(--muted,#777386);font-size:9px;font-weight:900;letter-spacing:.1em}
#ardyil125LearningCockpit .v125-stat strong{display:block;margin-top:5px;color:var(--ink,#252238);font-size:23px;font-weight:950;line-height:1.2;overflow-wrap:anywhere}
#ardyil125LearningCockpit .v125-stat small{display:block;margin-top:3px;color:var(--muted,#777386);font-size:10px;line-height:1.5}
#ardyil125LearningCockpit .v125-progress-wrap{margin:12px 0 15px}
#ardyil125LearningCockpit .v125-progress-meta{display:flex;justify-content:space-between;gap:10px;margin-bottom:7px;color:var(--muted,#777386);font-size:10px;font-weight:850}
#ardyil125LearningCockpit .v125-progress-track{height:9px;border-radius:99px;background:var(--line,#e6e2ed);overflow:hidden}
#ardyil125LearningCockpit .v125-progress-fill{height:100%;width:0;border-radius:inherit;background:linear-gradient(90deg,var(--accent,#735bd6),var(--accent-2,#39b99a));transition:width .2s ease}
#ardyil125LearningCockpit .v125-week-heading{margin:14px 0 8px;color:var(--ink,#252238);font-size:11px;font-weight:950}
#ardyil125LearningCockpit .v125-days{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:5px}
#ardyil125LearningCockpit .v125-day{min-width:0;padding:8px 2px 7px;border:1px solid var(--line,#e6e2ed);border-radius:12px;background:var(--bg,#f7f6fb);text-align:center}
#ardyil125LearningCockpit .v125-day.is-today{border-color:var(--accent,#735bd6);box-shadow:inset 0 0 0 1px var(--accent,#735bd6)}
#ardyil125LearningCockpit .v125-day-label{display:block;color:var(--muted,#777386);font-size:9px;font-weight:850}
#ardyil125LearningCockpit .v125-day-bar{display:flex;align-items:flex-end;justify-content:center;height:35px;margin:5px auto 4px}
#ardyil125LearningCockpit .v125-day-fill{display:block;width:13px;min-height:4px;max-height:32px;border-radius:99px;background:var(--accent,#735bd6);opacity:.82}
#ardyil125LearningCockpit .v125-day strong{display:block;color:var(--ink,#252238);font-size:10px}
#ardyil125LearningCockpit .v125-settings{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:9px;margin:15px 0 12px}
#ardyil125LearningCockpit .v125-field{display:grid;gap:6px;min-width:0}
#ardyil125LearningCockpit .v125-field label{color:var(--muted,#777386);font-size:10px;font-weight:900}
#ardyil125LearningCockpit .v125-field select{width:100%;min-height:42px;padding:9px 10px;border:1px solid var(--line,#e6e2ed);border-radius:12px;background:var(--paper,#fff);color:var(--ink,#252238);font:inherit;font-size:11px;font-weight:750}
#ardyil125LearningCockpit .v125-record{width:100%;min-height:46px;padding:11px 14px;border:0;border-radius:14px;background:var(--accent,#735bd6);color:#fff;font-size:12px;font-weight:950;cursor:pointer}
#ardyil125LearningCockpit .v125-record:focus-visible,
#ardyil125LearningCockpit .v125-shortcut:focus-visible,
#ardyil125LearningCockpit .v125-field select:focus-visible{outline:3px solid var(--accent-2,#39b99a);outline-offset:3px}
#ardyil125LearningCockpit .v125-status{min-height:18px;margin:9px 1px 0;color:var(--muted,#777386);font-size:10px;line-height:1.5}
#ardyil125LearningCockpit .v125-shortcuts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:7px;margin-top:13px}
#ardyil125LearningCockpit .v125-shortcut{min-width:0;min-height:43px;padding:8px 5px;border:1px solid var(--line,#e6e2ed);border-radius:12px;background:var(--paper,#fff);color:var(--ink,#252238);font-size:10px;font-weight:850;cursor:pointer}
#ardyil125LearningCockpit .v125-note{margin:12px 1px 0;color:var(--muted,#777386);font-size:9px;line-height:1.6}
@media(max-width:420px){
  #ardyil125LearningCockpit{padding:14px;border-radius:20px}
  #ardyil125LearningCockpit .v125-shortcuts{grid-template-columns:repeat(2,minmax(0,1fr))}
  #ardyil125LearningCockpit .v125-day{padding-left:1px;padding-right:1px}
}
@media(prefers-reduced-motion:reduce){
  #ardyil125LearningCockpit *,
  #ardyil125LearningCockpit *::before,
  #ardyil125LearningCockpit *::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}
}
</style>'''

SCRIPT = r'''<script id="ardyil125-learning-cockpit-script">
(function () {
  "use strict";
  var STORAGE_KEY = "ardyil_v125_study_plan_v1";
  var FOCUS = {
    vocabulary: "Kosakata",
    grammar: "Tata bahasa",
    listening: "Mendengarkan",
    speaking: "Berbicara",
    writing: "Menulis",
    reading: "Membaca"
  };
  var GOALS = [3, 5, 7, 10, 14];
  var DAY_LABELS = ["Min", "Sen", "Sel", "Rab", "Kam", "Jum", "Sab"];

  function dateKey(date) {
    var y = date.getFullYear();
    var m = String(date.getMonth() + 1).padStart(2, "0");
    var d = String(date.getDate()).padStart(2, "0");
    return y + "-" + m + "-" + d;
  }

  function readState() {
    var raw = {};
    try {
      raw = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
    } catch (_error) {
      raw = {};
    }
    var sessions = {};
    if (raw && raw.sessions && typeof raw.sessions === "object" && !Array.isArray(raw.sessions)) {
      Object.entries(raw.sessions).slice(-90).forEach(function (entry) {
        var key = entry[0];
        var value = Math.floor(Number(entry[1]));
        if (/^\d{4}-\d{2}-\d{2}$/.test(key) && Number.isFinite(value) && value >= 0) {
          sessions[key] = Math.min(20, value);
        }
      });
    }
    var goal = Number(raw && raw.goal);
    var focus = raw && Object.prototype.hasOwnProperty.call(FOCUS, raw.focus) ? raw.focus : "vocabulary";
    return {
      goal: GOALS.indexOf(goal) >= 0 ? goal : 5,
      focus: focus,
      sessions: sessions
    };
  }

  var state = readState();

  function saveState() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify({
        schemaVersion: 1,
        goal: state.goal,
        focus: state.focus,
        sessions: state.sessions
      }));
      return true;
    } catch (_error) {
      return false;
    }
  }

  function mondayOf(date) {
    var monday = new Date(date.getFullYear(), date.getMonth(), date.getDate());
    monday.setDate(monday.getDate() - ((monday.getDay() + 6) % 7));
    return monday;
  }

  function getWeekDays() {
    var monday = mondayOf(new Date());
    return Array.from({ length: 7 }, function (_unused, index) {
      var day = new Date(monday);
      day.setDate(monday.getDate() + index);
      return day;
    });
  }

  function mount() {
    var dashboard = document.getElementById("page-dashboard");
    if (!dashboard || document.getElementById("ardyil125LearningCockpit")) return;

    var panel = document.createElement("section");
    panel.id = "ardyil125LearningCockpit";
    panel.setAttribute("aria-labelledby", "v125Heading");
    panel.innerHTML = [
      '<div class="v125-head">',
        '<div><span class="v125-kicker">ARDYIL 125.0 · PERSONAL LEARNING COCKPIT</span>',
        '<h2 id="v125Heading">Rencana belajar pribadi</h2>',
        '<p class="v125-intro">Atur fokus, tetapkan target mingguan, dan lihat konsistensi belajarmu.</p></div>',
        '<span class="v125-offline">OFFLINE</span>',
      '</div>',
      '<div class="v125-stats">',
        '<div class="v125-stat"><span class="v125-stat-label">SESI MINGGU INI</span><strong id="v125Sessions">0</strong><small id="v125GoalCaption">Target 5 sesi</small></div>',
        '<div class="v125-stat"><span class="v125-stat-label">FOKUS BELAJAR</span><strong id="v125FocusCaption">Kosakata</strong><small>Prioritas latihanmu</small></div>',
      '</div>',
      '<div class="v125-progress-wrap">',
        '<div class="v125-progress-meta"><span id="v125ProgressLabel">Progres target mingguan</span><span id="v125ProgressPercent">0%</span></div>',
        '<div class="v125-progress-track" role="progressbar" id="v125Progress" aria-label="Progres target sesi mingguan" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><div class="v125-progress-fill" id="v125ProgressFill"></div></div>',
      '</div>',
      '<div class="v125-week-heading" id="v125WeekCaption">Aktivitas tujuh hari</div>',
      '<div class="v125-days" id="v125WeekDays" role="group" aria-label="Catatan sesi per hari"></div>',
      '<div class="v125-settings">',
        '<div class="v125-field"><label for="v125Focus">Fokus minggu ini</label><select id="v125Focus">',
          '<option value="vocabulary">Kosakata</option><option value="grammar">Tata bahasa</option><option value="listening">Mendengarkan</option><option value="speaking">Berbicara</option><option value="writing">Menulis</option><option value="reading">Membaca</option>',
        '</select></div>',
        '<div class="v125-field"><label for="v125Goal">Target sesi per minggu</label><select id="v125Goal">',
          '<option value="3">3 sesi</option><option value="5">5 sesi</option><option value="7">7 sesi</option><option value="10">10 sesi</option><option value="14">14 sesi</option>',
        '</select></div>',
      '</div>',
      '<button type="button" class="v125-record" id="v125RecordSession">Catat satu sesi selesai</button>',
      '<div class="v125-status" id="v125Status" role="status" aria-live="polite">Catatan sesi disimpan secara lokal pada perangkat ini.</div>',
      '<div class="v125-shortcuts" aria-label="Akses cepat ARDYIL">',
        '<button type="button" class="v125-shortcut" data-v125-route="map">Jalur belajar</button>',
        '<button type="button" class="v125-shortcut" data-v125-route="belajar">Latihan</button>',
        '<button type="button" class="v125-shortcut" data-v125-route="kamus">Kamus</button>',
        '<button type="button" class="v125-shortcut" data-v125-route="profil">Profil</button>',
      '</div>',
      '<p class="v125-note">Sesi dicatat manual oleh pengguna. Catatan planner ini berdiri terpisah dari XP, koin, dan penyelesaian materi. Tidak ada data yang dikirim ke server.</p>'
    ].join("");

    var analytics = dashboard.querySelector("#dashboardAnalytics");
    if (analytics) analytics.before(panel);
    else dashboard.appendChild(panel);

    var focusSelect = panel.querySelector("#v125Focus");
    var goalSelect = panel.querySelector("#v125Goal");
    var recordButton = panel.querySelector("#v125RecordSession");

    focusSelect.value = state.focus;
    goalSelect.value = String(state.goal);

    focusSelect.addEventListener("change", function () {
      state.focus = Object.prototype.hasOwnProperty.call(FOCUS, focusSelect.value) ? focusSelect.value : "vocabulary";
      var saved = saveState();
      render(saved ? "Fokus belajar disimpan pada perangkat ini." : "Penyimpanan lokal tidak tersedia pada sesi ini.");
    });

    goalSelect.addEventListener("change", function () {
      var nextGoal = Number(goalSelect.value);
      state.goal = GOALS.indexOf(nextGoal) >= 0 ? nextGoal : 5;
      var saved = saveState();
      render(saved ? "Target mingguan berhasil diperbarui." : "Penyimpanan lokal tidak tersedia pada sesi ini.");
    });

    recordButton.addEventListener("click", function () {
      var today = dateKey(new Date());
      state.sessions[today] = Math.min(20, (Number(state.sessions[today]) || 0) + 1);
      var saved = saveState();
      render(saved ? "Satu sesi belajar berhasil dicatat." : "Sesi tampil, tetapi penyimpanan lokal gagal.");
    });

    panel.querySelectorAll("[data-v125-route]").forEach(function (button) {
      button.addEventListener("click", function () {
        var targetPage = button.getAttribute("data-v125-route");
        if (typeof window.go === "function") {
          window.go(targetPage);
          return;
        }
        var drawerLink = document.querySelector('.drawer-link[data-page="' + targetPage + '"]');
        if (drawerLink) drawerLink.click();
      });
    });

    function render(message) {
      var days = getWeekDays();
      var total = days.reduce(function (sum, day) {
        return sum + (Number(state.sessions[dateKey(day)]) || 0);
      }, 0);
      var percent = Math.min(100, Math.round((total / state.goal) * 100));
      var first = days[0];
      var last = days[6];
      var range = first.toLocaleDateString("id-ID", { day: "numeric", month: "short" }) +
        " – " + last.toLocaleDateString("id-ID", { day: "numeric", month: "short" });

      panel.querySelector("#v125Sessions").textContent = String(total);
      panel.querySelector("#v125GoalCaption").textContent = "Target " + state.goal + " sesi";
      panel.querySelector("#v125FocusCaption").textContent = FOCUS[state.focus];
      panel.querySelector("#v125WeekCaption").textContent = "Aktivitas minggu ini · " + range;
      panel.querySelector("#v125ProgressLabel").textContent = total >= state.goal ?
        "Target mingguan tercapai" : "Sisa " + (state.goal - total) + " sesi menuju target";
      panel.querySelector("#v125ProgressPercent").textContent = percent + "%";
      panel.querySelector("#v125Progress").setAttribute("aria-valuenow", String(percent));
      panel.querySelector("#v125ProgressFill").style.width = percent + "%";

      var weekContainer = panel.querySelector("#v125WeekDays");
      weekContainer.textContent = "";
      var todayKey = dateKey(new Date());
      days.forEach(function (day) {
        var key = dateKey(day);
        var count = Number(state.sessions[key]) || 0;
        var cell = document.createElement("div");
        cell.className = "v125-day" + (key === todayKey ? " is-today" : "");
        cell.setAttribute("aria-label", DAY_LABELS[day.getDay()] + ": " + count + " sesi");
        var label = document.createElement("span");
        label.className = "v125-day-label";
        label.textContent = DAY_LABELS[day.getDay()];
        var bar = document.createElement("span");
        bar.className = "v125-day-bar";
        var fill = document.createElement("span");
        fill.className = "v125-day-fill";
        fill.style.height = (count ? Math.min(32, 8 + count * 6) : 4) + "px";
        bar.appendChild(fill);
        var value = document.createElement("strong");
        value.textContent = String(count);
        cell.append(label, bar, value);
        weekContainer.appendChild(cell);
      });

      var status = panel.querySelector("#v125Status");
      if (message) status.textContent = message;
      else if (total >= state.goal) status.textContent = "Target minggu ini tercapai. Pertahankan konsistensinya.";
      else status.textContent = "Tersimpan lokal · " + (state.goal - total) + " sesi lagi untuk mencapai target.";
      focusSelect.value = state.focus;
      goalSelect.value = String(state.goal);
    }

    render();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", mount, { once: true });
  } else {
    mount();
  }
})();
</script>'''

def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: apply-125-upgrade.py <packaged-index.html>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    if not path.is_file():
        raise SystemExit(f"HTML asset tidak ditemukan: {path}")
    source = path.read_text(encoding="utf-8")
    if 'id="page-dashboard"' not in source:
        raise SystemExit("Halaman dashboard ARDYIL tidak ditemukan.")
    if 'id="ardyil125-learning-cockpit-style"' in source or 'id="ardyil125-learning-cockpit-script"' in source:
        raise SystemExit("ARDYIL 125.0 sudah diterapkan; hentikan untuk mencegah injeksi ganda.")
    match = re.search(r"</body\s*>", source, flags=re.IGNORECASE)
    if not match:
        raise SystemExit("Tag penutup body tidak ditemukan; HTML tidak diubah.")
    insertion = "\n" + STYLE + "\n" + SCRIPT + "\n"
    path.write_text(source[:match.start()] + insertion + source[match.start():], encoding="utf-8")
    print("ARDYIL 125.0 Learning Cockpit injected into the packaged dashboard.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
