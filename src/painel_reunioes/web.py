"""Trilingual web page (EN default, PT, ES) — dark premium, neon cyan."""

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 1282 — Meeting Dashboard</title>
<style>
:root{--bg:#03101a;--card:rgba(10,38,54,.72);--line:#0f4258;--cyan:#00e5ff;
--cyan2:#37f4d4;--rose:#ff5470;--amber:#ffe45e;--txt:#e8fbff;--mut:#8fd3e4}
*{box-sizing:border-box}
body{margin:0;font-family:"Segoe UI",system-ui,Arial,sans-serif;color:var(--txt);
background:radial-gradient(900px 500px at 85% -10%,rgba(0,229,255,.20),transparent 60%),
radial-gradient(700px 420px at -10% 110%,rgba(55,244,212,.12),transparent 60%),var(--bg)}
.wrap{max-width:1120px;margin:0 auto;padding:22px 16px 40px}
header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.brand{display:flex;gap:14px;align-items:center;flex-wrap:wrap}
.logo{width:52px;height:52px;border-radius:15px;display:grid;place-items:center;
background:linear-gradient(135deg,#00394d,#006b85);border:1px solid var(--line);
box-shadow:0 0 22px rgba(0,229,255,.35);font-size:25px}
h1{margin:0;font-size:clamp(24px,4vw,36px);letter-spacing:.2px}
.sub{color:var(--mut);margin-top:3px;max-width:620px}
.langs{display:flex;gap:6px;flex-wrap:wrap}
.langs button,.pill{background:rgba(0,229,255,.08);color:var(--txt);border:1px solid var(--line);
border-radius:999px;padding:8px 15px;cursor:pointer;font-weight:700}
.langs button.on{background:var(--cyan);color:#02222e;border-color:var(--cyan);
box-shadow:0 0 16px rgba(0,229,255,.55)}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:20px;
backdrop-filter:blur(10px);box-shadow:0 14px 34px rgba(0,0,0,.35)}
.hero{grid-column:span 2;background:linear-gradient(140deg,rgba(0,80,105,.75),rgba(6,32,48,.8));
border-color:#14607e}
@media(max-width:640px){.hero{grid-column:span 1}}
.label{color:var(--mut);text-transform:uppercase;letter-spacing:.14em;font-size:12px;font-weight:700}
.big{font-size:clamp(52px,9vw,88px);font-weight:800;line-height:1;margin:8px 0 2px;
background:linear-gradient(90deg,#fff,var(--cyan));-webkit-background-clip:text;
background-clip:text;color:transparent;text-shadow:none}
.unit{font-size:20px;color:var(--cyan2);font-weight:700}
.num{font-size:38px;font-weight:800;margin:6px 0 2px}
.note{color:var(--mut);font-size:14px}
.bar-row{display:grid;grid-template-columns:minmax(110px,180px) 1fr minmax(84px,auto);
gap:12px;align-items:center;margin:13px 0}
.bar-track{position:relative;height:22px;background:rgba(255,255,255,.07);
border-radius:8px;overflow:visible}
.bar{height:100%;border-radius:8px;background:linear-gradient(90deg,#0077b6,var(--cyan));
box-shadow:0 0 14px rgba(0,229,255,.45);min-width:3px}
.bar.over{background:linear-gradient(90deg,#a4133c,var(--rose));box-shadow:0 0 14px rgba(255,84,112,.5)}
.goal-line{position:absolute;top:-5px;bottom:-5px;width:2px;background:var(--amber);
box-shadow:0 0 8px rgba(255,228,94,.8)}
.bar-val{font-weight:800;text-align:right;white-space:nowrap}
table{width:100%;border-collapse:collapse;font-size:14px}
th,td{padding:9px 8px;text-align:right;border-bottom:1px solid rgba(143,211,228,.16)}
th:first-child,td:first-child{text-align:left}
th{color:var(--mut);font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.over-txt{color:var(--rose);font-weight:800}
textarea{width:100%;min-height:150px;background:rgba(0,0,0,.35);color:var(--txt);
border:1px solid var(--line);border-radius:14px;padding:12px;font-family:Consolas,monospace}
.actions{display:flex;gap:10px;flex-wrap:wrap;margin-top:12px}
.actions button{background:var(--cyan);color:#02222e;border:0;border-radius:999px;
padding:11px 20px;font-weight:800;cursor:pointer}
.actions button.ghost{background:transparent;color:var(--cyan);border:1px solid var(--cyan)}
.err{color:var(--rose);min-height:20px;margin-top:8px}
footer{color:var(--mut);margin-top:24px;font-size:13px}
</style>
</head>
<body>
<div class="wrap">
<header>
  <div class="brand"><div class="logo">◷</div>
    <div><h1 data-i18n="title"></h1><div class="sub" data-i18n="subtitle"></div></div>
  </div>
  <nav class="langs" aria-label="Language">
    <button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button>
  </nav>
</header>

<section class="grid">
  <div class="card hero">
    <div class="label" data-i18n="heroLabel"></div>
    <div><span class="big" id="heroHours">–</span> <span class="unit" data-i18n="hoursUnit"></span></div>
    <div class="note" id="heroNote"></div>
  </div>
  <div class="card"><div class="label" data-i18n="goalPct"></div>
    <div class="num" id="goalPct">–</div><div class="note" data-i18n="goalPctNote"></div></div>
  <div class="card"><div class="label" data-i18n="cost"></div>
    <div class="num" id="cost">–</div><div class="note" data-i18n="costNote"></div></div>
  <div class="card"><div class="label" data-i18n="avgMeeting"></div>
    <div class="num" id="avgMeeting">–</div><div class="note" data-i18n="avgNote"></div></div>
  <div class="card"><div class="label" data-i18n="trend"></div>
    <div class="num" id="trend">–</div><div class="note" data-i18n="trendNote"></div></div>
</section>

<section class="card" style="margin-top:16px">
  <div class="label" data-i18n="barsTitle"></div>
  <div id="bars"></div>
  <div class="note" id="aboveGoal"></div>
</section>

<section class="card" style="margin-top:16px;overflow-x:auto">
  <div class="label" data-i18n="rankingTitle"></div>
  <table><thead><tr>
    <th data-i18n="thTeam"></th><th data-i18n="thMeetings"></th><th data-i18n="thHours"></th>
    <th data-i18n="thPerPerson"></th><th data-i18n="thGoal"></th><th data-i18n="thCost"></th>
  </tr></thead><tbody id="ranking"></tbody></table>
</section>

<section class="card" style="margin-top:16px">
  <div class="label" data-i18n="inputTitle"></div>
  <p class="note" data-i18n="inputHelp"></p>
  <textarea id="input" spellcheck="false"></textarea>
  <div class="actions">
    <button id="analyze" data-i18n="analyze"></button>
    <button id="demo" class="ghost" data-i18n="loadDemo"></button>
  </div>
  <div class="err" id="error"></div>
</section>
<footer data-i18n="footer"></footer>
</div>

<script>
const I18N = {
en:{title:"Meeting Dashboard",subtitle:"Meeting numbers and goals by team and week — local and private, nothing leaves this machine.",
heroLabel:"Hours in meetings (person-hours)",hoursUnit:"h",goalPct:"Of the weekly goal",goalPctNote:"Total vs. goal × team-weeks",
cost:"Estimated cost",costNote:"Person-hours × average hourly cost",avgMeeting:"Avg per meeting",avgNote:"Person-hours per meeting",
trend:"Week trend",trendNote:"Last week vs. first week",barsTitle:"Hours per team / week vs. goal (yellow line)",
rankingTitle:"Team ranking",thTeam:"Team",thMeetings:"Meetings",thHours:"Hours",thPerPerson:"h / person",thGoal:"% of goal",thCost:"Cost",
inputTitle:"Your data (JSON)",inputHelp:"goal_hours_per_week plus records with team, week, meetings and total_hours — or duration_hours × participants. Optional: people, hourly_cost.",
analyze:"Analyze",loadDemo:"Load demo",footer:"ARA 1282 · runs only on 127.0.0.1:12820 · demo data is fictional (2026-12-17).",
heroNote:"{meetings} meetings · {teams} teams · {weeks} weeks",above:"Above goal: {list}",noneAbove:"No team-week above the goal. 🎉",
errPrefix:"Could not analyze: "},
pt:{title:"Painel de Reuniões",subtitle:"Números e metas de reuniões por equipe e semana — local e privado, nada sai desta máquina.",
heroLabel:"Horas em reunião (pessoa-horas)",hoursUnit:"h",goalPct:"Da meta semanal",goalPctNote:"Total vs. meta × equipe-semanas",
cost:"Custo estimado",costNote:"Pessoa-horas × custo-hora médio",avgMeeting:"Média por reunião",avgNote:"Pessoa-horas por reunião",
trend:"Tendência semanal",trendNote:"Última semana vs. primeira",barsTitle:"Horas por equipe / semana vs. meta (linha amarela)",
rankingTitle:"Ranking de equipes",thTeam:"Equipe",thMeetings:"Reuniões",thHours:"Horas",thPerPerson:"h / pessoa",thGoal:"% da meta",thCost:"Custo",
inputTitle:"Seus dados (JSON)",inputHelp:"goal_hours_per_week e records com team, week, meetings e total_hours — ou duration_hours × participants. Opcional: people, hourly_cost.",
analyze:"Analisar",loadDemo:"Carregar demo",footer:"ARA 1282 · roda só em 127.0.0.1:12820 · dados da demo são fictícios (2026-12-17).",
heroNote:"{meetings} reuniões · {teams} equipes · {weeks} semanas",above:"Acima da meta: {list}",noneAbove:"Nenhuma equipe-semana acima da meta. 🎉",
errPrefix:"Não foi possível analisar: "},
es:{title:"Panel de Reuniones",subtitle:"Números y metas de reuniones por equipo y semana — local y privado, nada sale de esta máquina.",
heroLabel:"Horas en reuniones (persona-horas)",hoursUnit:"h",goalPct:"De la meta semanal",goalPctNote:"Total vs. meta × equipo-semanas",
cost:"Costo estimado",costNote:"Persona-horas × costo por hora promedio",avgMeeting:"Promedio por reunión",avgNote:"Persona-horas por reunión",
trend:"Tendencia semanal",trendNote:"Última semana vs. primera",barsTitle:"Horas por equipo / semana vs. meta (línea amarilla)",
rankingTitle:"Ranking de equipos",thTeam:"Equipo",thMeetings:"Reuniones",thHours:"Horas",thPerPerson:"h / persona",thGoal:"% de la meta",thCost:"Costo",
inputTitle:"Tus datos (JSON)",inputHelp:"goal_hours_per_week y records con team, week, meetings y total_hours — o duration_hours × participants. Opcional: people, hourly_cost.",
analyze:"Analizar",loadDemo:"Cargar demo",footer:"ARA 1282 · funciona solo en 127.0.0.1:12820 · los datos de la demo son ficticios (2026-12-17).",
heroNote:"{meetings} reuniones · {teams} equipos · {weeks} semanas",above:"Por encima de la meta: {list}",noneAbove:"Ningún equipo-semana por encima de la meta. 🎉",
errPrefix:"No se pudo analizar: "}
};
let lang = localStorage.getItem("ara1282-lang") || "en";
if (!I18N[lang]) lang = "en";
let last = null;
const $ = id => document.getElementById(id);
const fmt = (n,d=1) => Number(n).toLocaleString(lang==="en"?"en-US":lang==="pt"?"pt-BR":"es-ES",
  {minimumFractionDigits:d,maximumFractionDigits:d});
function applyLang(){
  document.documentElement.lang = lang==="pt" ? "pt-BR" : lang;
  document.title = "ARA 1282 — " + I18N[lang].title;
  document.querySelectorAll("[data-i18n]").forEach(el =>
    el.textContent = I18N[lang][el.dataset.i18n] || el.dataset.i18n);
  document.querySelectorAll(".langs button").forEach(b =>
    b.classList.toggle("on", b.dataset.lang === lang));
  if (last) render(last);
}
function render(s){
  last = s; const t = I18N[lang], tot = s.totals;
  $("heroHours").textContent = fmt(tot.hours);
  $("heroNote").textContent = t.heroNote.replace("{meetings}",tot.meetings)
    .replace("{teams}",tot.teams).replace("{weeks}",tot.weeks);
  $("goalPct").textContent = tot.goal_pct==null ? "–" : fmt(tot.goal_pct)+"%";
  $("cost").textContent = fmt(tot.cost,0);
  $("avgMeeting").textContent = fmt(tot.avg_hours_per_meeting,2)+" h";
  $("trend").textContent = tot.trend_pct==null ? "–" :
    (tot.trend_pct>0?"+":"")+fmt(tot.trend_pct)+"%";
  const peak = Math.max(s.goal_hours_per_week, ...s.records.map(r=>r.hours), 1);
  $("bars").innerHTML = s.records.map(r =>
    `<div class="bar-row"><div>${r.team} · ${r.week}</div>
     <div class="bar-track"><div class="bar ${r.above_goal?"over":""}"
       style="width:${(100*r.hours/peak).toFixed(1)}%"></div>
       <div class="goal-line" style="left:${(100*s.goal_hours_per_week/peak).toFixed(1)}%"></div></div>
     <div class="bar-val ${r.above_goal?"over-txt":""}">${fmt(r.hours)} h${r.goal_pct==null?"":" · "+fmt(r.goal_pct)+"%"}</div></div>`).join("");
  $("aboveGoal").textContent = s.above_goal.length ?
    t.above.replace("{list}", s.above_goal.join(", ")) : t.noneAbove;
  $("ranking").innerHTML = s.ranking.map(r =>
    `<tr><td>${r.team}</td><td>${r.meetings}</td><td>${fmt(r.hours)}</td>
     <td>${r.hours_per_person==null?"–":fmt(r.hours_per_person,2)}</td>
     <td class="${r.above_goal?"over-txt":""}">${r.goal_pct==null?"–":fmt(r.goal_pct)+"%"}</td>
     <td>${fmt(r.cost,0)}</td></tr>`).join("");
}
async function loadDemo(){
  const demo = await (await fetch("/api/demo-input")).json();
  $("input").value = JSON.stringify(demo, null, 2);
  render(await (await fetch("/api/demo")).json());
}
$("analyze").onclick = async () => {
  $("error").textContent = "";
  try {
    const res = await fetch("/api/panel", {method:"POST",
      headers:{"Content-Type":"application/json"}, body:$("input").value});
    const data = await res.json();
    if (!res.ok) throw new Error(data.error || res.status);
    render(data);
  } catch(e){ $("error").textContent = I18N[lang].errPrefix + e.message; }
};
$("demo").onclick = loadDemo;
document.querySelectorAll(".langs button").forEach(b => b.onclick = () => {
  lang = b.dataset.lang; localStorage.setItem("ara1282-lang", lang); applyLang();
});
applyLang(); loadDemo();
</script>
</body>
</html>
"""
