// const app = document.querySelector("#app");
// let user = null,
//   charts = [];
// const $ = (s, p = document) => p.querySelector(s);
// const esc = (s) =>
//   String(s ?? "").replace(
//     /[&<>"']/g,
//     (m) =>
//       ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[
//         m
//       ],
//   );
// const api = async (path, opt = {}) => {
//   let headers =
//     opt.body instanceof FormData
//       ? opt.headers || {}
//       : { "Content-Type": "application/json", ...(opt.headers || {}) };
//   let r = await fetch("/api" + path, { ...opt, headers });
//   let d = (r.headers.get("content-type") || "").includes("json")
//     ? await r.json()
//     : r;
//   if (!r.ok) throw Error(d.error || "Something went wrong.");
//   return d;
// };
// function toast(msg, type = "ok") {
//   let e = document.createElement("div");
//   e.className = "toast " + (type === "error" ? "error" : "ok");
//   e.textContent = msg;
//   $("#toasts").append(e);
//   setTimeout(() => e.remove(), 4000);
// }
// function icon(name) {
//   return `<i data-lucide="${name}"></i>`;
// }
// function render() {
//   lucide.createIcons();
// }
// function pct(v) {
//   return Math.round(Number(v || 0));
// }
// function progress(v) {
//   let c = v >= 80 ? "good" : v >= 50 ? "mid" : "";
//   return `<div class="progress ${c}"><span style="width:${Math.min(100, pct(v))}%"></span></div>`;
// }
// function cards(items) {
//   return `<div class="grid">${items.map((x) => `<article class="card metric span-3"><div class="metric-icon">${icon(x.icon || "bar-chart-3")}</div><div class="metric-value">${esc(x.value)}</div><div class="metric-label">${esc(x.label)}</div></article>`).join("")}</div>`;
// }
// function table(records, cols) {
//   if (!records?.length)
//     return '<div class="empty">No records available yet.</div>';
//   return `<div class="table-wrap"><table><thead><tr>${cols.map((c) => `<th>${esc(c[1])}</th>`).join("")}</tr></thead><tbody>${records.map((r) => `<tr>${cols.map((c) => `<td>${esc(r[c[0]])}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
// }
// function chart(id, type, labels, data, label = "Score") {
//   setTimeout(() => {
//     let c = $("#" + id);
//     if (c)
//       charts.push(
//         new Chart(c, {
//           type,
//           data: {
//             labels,
//             datasets: [
//               {
//                 label,
//                 data,
//                 borderColor: "#4F46E5",
//                 backgroundColor:
//                   type === "line"
//                     ? "#4f46e525"
//                     : ["#4F46E5", "#14B8A6", "#D97706", "#2563EB"],
//                 fill: type === "line",
//                 tension: 0.35,
//               },
//             ],
//           },
//           options: {
//             responsive: true,
//             maintainAspectRatio: false,
//             plugins: { legend: { display: type !== "line" } },
//           },
//         }),
//       );
//   }, 0);
//   return `<div class="chart-box"><canvas id="${id}"></canvas></div>`;
// }
// const nav = {
//   student: [
//     [
//       "Overview",
//       [
//         ["dashboard", "Dashboard", "layout-dashboard"],
//         ["leaderboard", "Leaderboard", "trophy"],
//       ],
//     ],
//     [
//       "Predictions",
//       [
//         ["placement", "Placement prediction", "target"],
//         ["skill-gap", "Skill gap analyzer", "sparkles"],
//         ["career", "Career recommendation", "briefcase"],
//       ],
//     ],
//     [
//       "Growth tools",
//       [
//         ["mock-interview", "AI mock interview", "messages-square"],
//         ["resume", "Resume analyzer", "file-search"],
//         ["chatbot", "Career assistant", "bot"],
//         ["roadmap", "Placement roadmap", "map"],
//         ["aptitude", "Aptitude test", "notebook-pen"],
//         ["aptitude-history", "Aptitude history", "line-chart"],
//         ["eligibility", "Company eligibility", "building-2"],
//         ["certificate", "Certificates", "award"],
//       ],
//     ],
//   ],
//   faculty: [
//     [
//       "Overview",
//       [
//         ["faculty", "Faculty dashboard", "layout-dashboard"],
//         ["leaderboard", "Leaderboard", "trophy"],
//       ],
//     ],
//     [
//       "Reports",
//       [
//         ["chat-history", "Chat history", "message-circle"],
//         ["analytics", "Analytics", "chart-no-axes-combined"],
//         ["placement-report", "Placement report", "file-bar-chart"],
//         ["mock-analytics", "Interview analytics", "chart-column"],
//       ],
//     ],
//   ],
//   admin: [
//     [
//       "Overview",
//       [
//         ["admin", "Admin dashboard", "layout-dashboard"],
//         ["leaderboard", "Leaderboard", "trophy"],
//       ],
//     ],
//     [
//       "Reports",
//       [
//         ["chat-history", "Chat history", "message-circle"],
//         ["analytics", "Analytics", "chart-no-axes-combined"],
//         ["placement-report", "Placement report", "file-bar-chart"],
//         ["mock-analytics", "Interview analytics", "chart-column"],
//       ],
//     ],
//   ],
// };
// function shell(page, title, content) {
//   charts.forEach((x) => x.destroy());
//   charts = [];
//   let groups = nav[user.role] || [];
//   app.innerHTML = `<div class="shell"><aside class="sidebar" id="sidebar"><a href="#/dashboard" class="brand">${icon("graduation-cap")} CampusAI</a><nav>${groups.map((g) => `<div class="nav-label">${g[0]}</div>${g[1].map((n) => `<a class="nav-item ${page === n[0] ? "active" : ""}" href="#/${n[0]}">${icon(n[2])}<span>${n[1]}</span></a>`).join("")}`).join("")}</nav><div class="side-footer"><div class="user-chip"><span class="avatar">${esc(user.name[0])}</span><span><strong>${esc(user.name)}</strong><br><small>${esc(user.role)}</small></span></div><div class="actions" style="justify-content:space-between;margin-top:10px"><button class="btn btn-ghost" id="theme">${icon("moon")}</button><button class="btn btn-ghost" id="logout">${icon("log-out")}</button></div></div></aside><main class="main"><header class="topbar"><div><button class="btn btn-ghost mobile-menu" id="menu">${icon("menu")}</button><h1 style="font-size:1.8rem">${title}</h1><p>CampusAI / ${title}</p></div><span class="pill">${icon("bell")} Ready</span></header><section class="content">${content}</section></main></div>`;
//   $("#logout").onclick = logout;
//   $("#theme").onclick = toggleTheme;
//   let m = $("#menu");
//   if (m) m.onclick = () => $("#sidebar").classList.toggle("open");
//   render();
// }
// function landing() {
//   app.innerHTML = `<div class="landing"><nav class="public-nav"><div class="brand">${icon("graduation-cap")} CampusAI</div><div class="actions"><button class="btn btn-ghost" id="theme">${icon("moon")}</button><a class="btn btn-secondary" href="#/login">Sign in</a></div></nav><section class="hero"><div class="hero-inner"><span class="eyebrow">Your career command center</span><h1>Move from campus to career with clarity.</h1><p>CampusAI turns your academic profile, skill development and practice into a focused placement plan.</p><div class="actions"><a class="btn btn-primary" href="#/register">Build your roadmap ${icon("arrow-right")}</a><a class="btn btn-secondary" href="#/login">I already have an account</a></div></div></section><section class="feature-wrap"><div class="feature-grid">${[
//     [
//       "target",
//       "Know your readiness",
//       "Placement predictions that make the next step clear.",
//     ],
//     [
//       "sparkles",
//       "Close the right gaps",
//       "Priority recommendations based on your profile.",
//     ],
//     [
//       "chart-no-axes-combined",
//       "Show your progress",
//       "Track practice, scores and career momentum.",
//     ],
//   ]
//     .map(
//       (x) =>
//         `<article class="card feature-card">${icon(x[0])}<h3>${x[1]}</h3><p>${x[2]}</p></article>`,
//     )
//     .join("")}</div></section></div>`;
//   $("#theme").onclick = toggleTheme;
//   render();
// }
// function authPage(type) {
//   let register = type === "register";
//   app.innerHTML = `<div class="landing"><nav class="public-nav"><a href="#/" class="brand">${icon("graduation-cap")} CampusAI</a><button class="btn btn-ghost" id="theme">${icon("moon")}</button></nav><section style="padding:40px 20px"><form class="card" id="authForm" style="max-width:420px;margin:auto"><span class="eyebrow">${register ? "Get started" : "Welcome back"}</span><h1 style="font-size:2rem;margin-top:8px">${register ? "Create your account" : "Sign in to CampusAI"}</h1><p class="muted">${register ? "Your personalized placement journey starts here." : "Pick up right where your career work left off."}</p>${register ? `<div class="field"><label for="name">Full name</label><input id="name" required></div>` : ""}<div class="field" style="margin-top:14px"><label for="email">Email</label><input id="email" type="email" required></div><div class="field" style="margin-top:14px"><label for="password">Password</label><input id="password" type="password" required></div>${register ? `<div class="field" style="margin-top:14px"><label for="role">I am a</label><select id="role"><option value="student">Student</option><option value="faculty">Faculty</option><option value="admin">Admin</option></select></div>` : ""}<button class="btn btn-primary" style="width:100%;margin-top:22px">${register ? "Create account" : "Sign in"} ${icon("arrow-right")}</button><p class="muted" style="text-align:center">${register ? 'Already registered? <a href="#/login" style="color:var(--color-primary)">Sign in</a>' : 'New to CampusAI? <a href="#/register" style="color:var(--color-primary)">Create an account</a>'}</p></form></section></div>`;
//   $("#theme").onclick = toggleTheme;
//   $("#authForm").onsubmit = async (e) => {
//     e.preventDefault();
//     try {
//       if (register) {
//         await api("/auth/register", {
//           method: "POST",
//           body: JSON.stringify({
//             name: $("#name").value,
//             email: $("#email").value,
//             password: $("#password").value,
//             role: $("#role").value,
//           }),
//         });
//         toast("Registration successful. Sign in to continue.");
//         location.hash = "#/login";
//       } else {
//         let d = await api("/auth/login", {
//           method: "POST",
//           body: JSON.stringify({
//             email: $("#email").value,
//             password: $("#password").value,
//           }),
//         });
//         user = d.user;
//         location.hash =
//           "#/" +
//           (user.role === "student"
//             ? "dashboard"
//             : user.role === "faculty"
//               ? "faculty"
//               : "admin");
//       }
//     } catch (e) {
//       toast(e.message, "error");
//     }
//   };
//   render();
// }
// async function dashboard() {
//   let d = await api("/student/dashboard");
//   let latest = d.latest || {},
//     hist = d.history || [],
//     p = pct(latest.placement_probability);
//   shell(
//     "dashboard",
//     "Student dashboard",
//     !d.latest
//       ? `<article class="card empty">${icon("target")}<h3>Start with a placement prediction</h3><p>Complete your profile to unlock your readiness dashboard.</p><a class="btn btn-primary" href="#/placement">Make prediction</a></article>`
//       : `${cards([
//           {
//             label: "Career score",
//             value: `${latest.career_score}/100`,
//             icon: "award",
//           },
//           { label: "Placement probability", value: `${p}%`, icon: "target" },
//           {
//             label: "Recommended role",
//             value: latest.recommended_role,
//             icon: "briefcase",
//           },
//         ])}<div class="grid" style="margin-top:24px"><article class="card span-8"><h3>Career score trend</h3>${chart(
//           "careerTrend",
//           "line",
//           hist.map((x) => x.created_at),
//           hist.map((x) => x.career_score),
//           "Career score",
//         )}</article><article class="card span-4"><h3>Placement readiness</h3><div class="gauge" style="--value:${p}"><strong>${p}%</strong></div>${progress(p)}<p class="muted">${p >= 80 ? "Excellent — you are placement ready." : p >= 60 ? "Good progress. A few skills can make the difference." : "Focus on fundamentals to reduce placement risk."}</p></article><article class="card span-12"><div class="table-tools"><h3>Prediction history</h3><a class="btn btn-secondary" href="/api/report">${icon("download")} PDF report</a></div>${table(
//           hist,
//           [
//             ["created_at", "Date"],
//             ["career_score", "Career score"],
//             ["placement_probability", "Placement probability"],
//           ],
//         )}</article></div>`,
//   );
// }
// function placementForm() {
//   let fields = [
//     ["cgpa", "CGPA", "number", 7.5, 0, 10, 0.1],
//     ["attendance", "Attendance (%)", "number", 80, 0, 100, 1],
//     ["backlogs", "Backlogs", "number", 0, 0, 10, 1],
//     ["programming_skill", "Programming skill", "range", 7, 1, 10, 1],
//     ["aptitude_score", "Aptitude score", "range", 70, 0, 100, 1],
//     ["communication_skill", "Communication skill", "range", 7, 1, 10, 1],
//     ["problem_solving_skill", "Problem solving skill", "range", 7, 1, 10, 1],
//     ["projects", "Projects", "number", 2, 0, 10, 1],
//     ["certifications", "Certifications", "number", 1, 0, 10, 1],
//     ["hackathons", "Hackathons", "number", 0, 0, 10, 1],
//   ];
//   shell(
//     "placement",
//     "Placement prediction",
//     `<article class="card"><p class="muted">Enter the same academic and skill inputs used by your current CampusAI profile.</p><form id="placementForm" class="form-grid" style="margin-top:20px">${fields.map((f) => `<div class="field"><label>${f[1]}</label><div class="range-row"><input id="${f[0]}" type="${f[2]}" value="${f[3]}" min="${f[4]}" max="${f[5]}" step="${f[6]}"><span class="pill" data-out="${f[0]}">${f[3]}</span></div></div>`).join("")}<div class="field"><label>Internship</label><select id="internship"><option>Yes</option><option selected>No</option></select></div><div style="align-self:end"><button class="btn btn-primary">${icon("sparkles")} Predict placement</button></div></form></article><div id="predictionResult" style="margin-top:24px"></div>`,
//   );
//   $$("input[type=range]").forEach(
//     (x) => (x.oninput = () => ($(`[data-out=${x.id}]`).textContent = x.value)),
//   );
//   $("#placementForm").onsubmit = async (e) => {
//     e.preventDefault();
//     try {
//       let d = {};
//       fields.forEach((x) => (d[x[0]] = Number($("#" + x[0]).value)));
//       d.internship = $("#internship").value;
//       let r = await api("/predict-placement", {
//         method: "POST",
//         body: JSON.stringify(d),
//       });
//       $("#predictionResult").innerHTML =
//         `<article class="card"><span class="badge ${r.status === "Placed" ? "success" : "danger"}">${icon(r.status === "Placed" ? "circle-check" : "circle-x")} ${r.status === "Placed" ? "Placement ready" : "Not ready yet"}</span><h2 style="margin-top:12px">${r.career_score}/100 career score</h2><p class="muted">${r.recommended_role} is your current recommended role.</p>${progress(r.probability)}<strong>${r.probability.toFixed(2)}% placement probability</strong></article>`;
//       render();
//       toast("Placement prediction generated.");
//     } catch (e) {
//       toast(e.message, "error");
//     }
//   };
// }
// const $$ = (s, p = document) => [...p.querySelectorAll(s)];
// function quickForm(page, title, fields, endpoint, key, renderResult) {
//   shell(
//     page,
//     title,
//     `<article class="card"><form id="toolForm" class="form-grid">${fields.map((f) => `<div class="field"><label>${f[1]}</label><input id="${f[0]}" type="range" min="${f[2]}" max="${f[3]}" value="${f[4]}"><span class="pill" data-out="${f[0]}">${f[4]}</span></div>`).join("")}<div style="align-self:end"><button class="btn btn-primary">${icon("sparkles")} Analyze</button></div></form></article><div id="toolResult" style="margin-top:24px"></div>`,
//   );
//   $$("input").forEach(
//     (x) => (x.oninput = () => ($(`[data-out=${x.id}]`).textContent = x.value)),
//   );
//   $("#toolForm").onsubmit = async (e) => {
//     e.preventDefault();
//     try {
//       let d = {};
//       fields.forEach((f) => (d[f[0]] = Number($("#" + f[0]).value)));
//       let r = await api(endpoint, { method: "POST", body: JSON.stringify(d) });
//       $("#toolResult").innerHTML = renderResult(r[key]);
//       render();
//     } catch (e) {
//       toast(e.message, "error");
//     }
//   };
// }
// function skillGap() {
//   let f = [
//     ["cgpa", "CGPA", 0, 10, 7.5],
//     ["attendance", "Attendance", 0, 100, 80],
//     ["communication_skill", "Communication", 1, 10, 7],
//     ["programming_skill", "Programming", 1, 10, 7],
//     ["problem_solving", "Problem solving", 1, 10, 7],
//     ["aptitude", "Aptitude", 0, 100, 70],
//     ["projects", "Projects", 0, 20, 1],
//     ["certifications", "Certifications", 0, 20, 0],
//     ["hackathons", "Hackathons", 0, 20, 0],
//     ["backlogs", "Backlogs", 0, 10, 0],
//   ];
//   quickForm(
//     "skill-gap",
//     "AI skill gap analyzer",
//     f,
//     "/skill-gap",
//     "recommendations",
//     (a) =>
//       a?.length
//         ? `<div class="grid">${a.map((x) => `<article class="card priority ${x.priority} span-4"><span class="badge ${x.priority === "High" ? "danger" : x.priority === "Medium" ? "warning" : "pill"}">${x.priority} priority</span><h3 style="margin-top:14px">${esc(x.title)}</h3><p class="muted">${esc(x.description)}</p></article>`).join("")}</div>`
//         : '<article class="card empty">No major skill gaps were found — excellent work.</article>',
//   );
// }
// function career() {
//   let f = [
//     ["programming_skill", "Programming", 1, 10, 7],
//     ["communication_skill", "Communication", 1, 10, 7],
//     ["aptitude", "Aptitude score", 0, 100, 70],
//     ["problem_solving", "Problem solving", 1, 10, 7],
//   ];
//   quickForm(
//     "career",
//     "Career recommendation",
//     f,
//     "/career-recommendation",
//     "careers",
//     (a) =>
//       `<div class="grid">${a.map((x) => `<article class="card span-4"><div class="metric-icon">${icon("briefcase")}</div><h3>${esc(x.role)}</h3><p class="muted">Recommended skill focus</p><div class="actions" style="justify-content:flex-start;margin-top:16px">${x.skills.map((s) => `<span class="pill">${esc(s)}</span>`).join("")}</div></article>`).join("")}</div>`,
//   );
// }
// function mockInterview() {
//   shell(
//     "mock-interview",
//     "AI mock interview",
//     `<article class="card" id="mockSetup"><div class="form-grid"><div class="field"><label>Interview track</label><select id="track"><option>Python</option><option>Java</option><option>Web Development</option><option>Data Analyst</option></select></div><div class="field"><label>Questions</label><select id="count"><option value="3">3 questions</option><option value="5" selected>5 questions</option></select></div></div><button class="btn btn-primary" id="startMock" style="margin-top:20px">${icon("play")} Start interview</button></article><div id="interview"></div>`,
//   );
//   $("#startMock").onclick = async () => {
//     try {
//       let d = await api("/mock-interview/start", {
//         method: "POST",
//         body: JSON.stringify({
//           track: $("#track").value,
//           count: $("#count").value,
//         }),
//       });
//       $("#interview").innerHTML =
//         `<form class="card" id="answerForm" style="margin-top:24px"><span class="eyebrow">${esc(d.track)} track</span><h2>Answer each question thoughtfully</h2>${d.questions.map((q, i) => `<div class="field" style="margin-top:22px"><label>Question ${i + 1}</label><strong>${esc(q.question)}</strong><textarea class="answer" required placeholder="Write your answer…"></textarea></div>`).join("")}<button class="btn btn-primary" style="margin-top:20px">Submit interview</button></form>`;
//       $("#answerForm").onsubmit = submitMock;
//       render();
//     } catch (e) {
//       toast(e.message, "error");
//     }
//   };
// }
// async function submitMock(e) {
//   e.preventDefault();
//   try {
//     let r = await api("/mock-interview/answer", {
//       method: "POST",
//       body: JSON.stringify({ answers: $$(".answer").map((x) => x.value) }),
//     });
//     $("#interview").innerHTML =
//       `<article class="card" style="margin-top:24px"><div class="gauge" style="--value:${pct(r.score)}"><strong>${pct(r.score)}%</strong></div><h2 style="text-align:center">Interview complete</h2><p class="muted" style="text-align:center">${esc(r.feedback)}</p><div class="grid"><div class="span-6"><h3>Strengths</h3><p>${r.strengths.map(esc).join("<br>") || "Keep practicing."}</p></div><div class="span-6"><h3>Focus next</h3><p>${r.weaknesses.map(esc).join("<br>") || "None"}</p></div></div></article>`;
//     render();
//     toast("Interview result saved.");
//   } catch (e) {
//     toast(e.message, "error");
//   }
// }
// function resume() {
//   shell(
//     "resume",
//     "Resume analyzer",
//     `<article class="card"><form id="resumeForm"><label class="dropzone" for="resume">${icon("upload-cloud")}<h3>Drop your PDF resume here</h3><p>or choose a file, up to 10 MB</p><input id="resume" type="file" accept="application/pdf" class="hide"></label><button class="btn btn-primary" style="margin-top:20px">Analyze resume</button></form></article><div id="resumeResult" style="margin-top:24px"></div>`,
//   );
//   $("#resumeForm").onsubmit = async (e) => {
//     e.preventDefault();
//     try {
//       let f = new FormData();
//       f.append("resume", $("#resume").files[0]);
//       let r = await api("/resume/analyze", {
//         method: "POST",
//         headers: {},
//         body: f,
//       });
//       $("#resumeResult").innerHTML = `${cards([
//         { label: "Resume score", value: r.score + "/100", icon: "file-check" },
//         { label: "Role match", value: r.job_role, icon: "briefcase" },
//       ])}<div class="grid" style="margin-top:24px"><article class="card span-6"><h3>Found skills</h3><p>${r.skills.map((x) => `<span class="pill">${esc(x)}</span>`).join(" ") || "No skills detected."}</p><h3 style="margin-top:20px">Missing skills</h3><p>${r.missing_skills.map((x) => `<span class="badge warning">${esc(x)}</span>`).join(" ") || "None"}</p></article><article class="card span-6"><h3>Suggestions</h3><p>${r.suggestions.map((x) => "• " + esc(x)).join("<br>") || "Your resume looks well-rounded."}</p></article></div>`;
//       render();
//     } catch (e) {
//       toast(e.message, "error");
//     }
//   };
// }
// async function chatbot() {
//   let d = await api("/chatbot");
//   shell(
//     "chatbot",
//     "Career assistant",
//     `<article class="card chat"><div class="messages" id="messages"><div class="message bot">Hello! I’m your CampusAI Career Assistant. Ask about placements, resumes, interviews or skills.</div>${[
//       ...d.history,
//     ]
//       .reverse()
//       .map(
//         (x) =>
//           `<div class="message me">${esc(x.question)}</div><div class="message bot">${esc(x.answer)}</div>`,
//       )
//       .join(
//         "",
//       )}</div><form class="chat-form" id="chatForm"><input id="chatInput" placeholder="Ask about your career…" required><button class="btn btn-primary">${icon("send")}</button></form></article>`,
//   );
//   let box = $("#messages");
//   box.scrollTop = box.scrollHeight;
//   $("#chatForm").onsubmit = async (e) => {
//     e.preventDefault();
//     let q = $("#chatInput").value;
//     box.insertAdjacentHTML(
//       "beforeend",
//       `<div class="message me">${esc(q)}</div><div class="message bot" id="typing">Thinking…</div>`,
//     );
//     box.scrollTop = box.scrollHeight;
//     $("#chatInput").value = "";
//     try {
//       let r = await api("/chatbot", {
//         method: "POST",
//         body: JSON.stringify({ question: q }),
//       });
//       $("#typing").outerHTML =
//         `<div class="message bot">${esc(r.answer)}</div>`;
//     } catch (e) {
//       $("#typing").remove();
//       toast(e.message, "error");
//     }
//     box.scrollTop = box.scrollHeight;
//   };
// }
// async function roadmap() {
//   let d = await api("/roadmap");
//   let p = d.profile;
//   if (!p) {
//     shell(
//       "roadmap",
//       "Placement roadmap",
//       '<article class="card empty">Complete a placement prediction to generate your roadmap.</article>',
//     );
//     return;
//   }
//   shell(
//     "roadmap",
//     "Placement roadmap",
//     `${cards([
//       { label: "CGPA", value: p.cgpa, icon: "graduation-cap" },
//       {
//         label: "Programming",
//         value: p.programming_skill + "/10",
//         icon: "code-2",
//       },
//       { label: "Aptitude", value: p.aptitude + "/100", icon: "brain" },
//     ])}<article class="card" style="margin-top:24px"><h2>Your current focus</h2><p>${d.weak_areas.length ? d.weak_areas.map((x) => `<span class="badge warning">${esc(x)}</span>`).join(" ") : '<span class="badge success">Your foundation is strong.</span>'}</p><div class="roadmap"><section><h3>Week 1 — Programming</h3><p class="muted">Revise fundamentals, solve five coding problems daily and build confidence in DSA.</p></section><section><h3>Week 2 — SQL & aptitude</h3><p class="muted">Practice quantitative, reasoning and SQL basics for 30 minutes each day.</p></section><section><h3>Week 3 — Projects & communication</h3><p class="muted">Polish a portfolio project, publish it, and practice your self-introduction.</p></section><section><h3>Week 4 — Mock interviews</h3><p class="muted">Run technical and HR practice sessions, review feedback and repeat.</p></section></div></article>`,
//   );
// }
// async function aptitude(selectedCategory = null) {
//   try {
//     // Load available categories first
//     const categoryParam = selectedCategory
//       ? `?category=${encodeURIComponent(selectedCategory)}`
//       : "";

//     const d = await api(`/aptitude-test${categoryParam}`);

//     shell(
//       "aptitude",
//       "Online aptitude test",
//       `
//       <article class="card">
//         <div class="field">
//           <label for="category">Category</label>

//           <select id="category">
//             ${d.categories
//               .map(
//                 (category) =>
//                   `<option value="${esc(category)}" ${
//                     category === d.category ? "selected" : ""
//                   }>
//                     ${esc(category)}
//                   </option>`
//               )
//               .join("")}
//           </select>
//         </div>

//         <button
//           class="btn btn-secondary"
//           id="newTest"
//           type="button"
//           style="margin-top:16px"
//         >
//           ${icon("refresh-cw")} New question set
//         </button>
//       </article>

//       <form
//         class="card"
//         id="aptForm"
//         style="margin-top:24px"
//       >
//         <h2>${esc(d.category)}</h2>

//         ${d.questions
//           .map(
//             (q, i) => `
//               <div
//                 class="field"
//                 style="margin-top:20px"
//               >
//                 <label>Question ${i + 1}</label>

//                 <strong>
//                   ${esc(q.question)}
//                 </strong>

//                 <select class="apt-answer" required>
//                   <option value="" disabled selected>
//                     Select your answer
//                   </option>

//                   ${q.options
//                     .map(
//                       (option) =>
//                         `<option value="${esc(option)}">
//                           ${esc(option)}
//                         </option>`
//                     )
//                     .join("")}
//                 </select>
//               </div>
//             `
//           )
//           .join("")}

//         <button
//           class="btn btn-primary"
//           type="submit"
//           style="margin-top:20px"
//         >
//           ${icon("send")} Submit aptitude test
//         </button>
//       </form>

//       <div
//         id="aptResult"
//         style="margin-top:24px"
//       ></div>
//       `
//     );

//     // =====================================
//     // Category Change
//     // =====================================

//     $("#category").onchange = async (event) => {
//       const newCategory = event.target.value;

//       await aptitude(newCategory);
//     };

//     // =====================================
//     // New Question Set
//     // =====================================

//     $("#newTest").onclick = async () => {
//       const currentCategory = $("#category").value;

//       await aptitude(currentCategory);
//     };

//     // =====================================
//     // Submit Test
//     // =====================================

//     $("#aptForm").onsubmit = async (e) => {
//       e.preventDefault();

//       try {
//         const answers = $$(".apt-answer").map(
//           (select) => select.value
//         );

//         const r = await api("/aptitude-test", {
//           method: "POST",
//           body: JSON.stringify({
//             answers: answers
//           })
//         });

//         $("#aptResult").innerHTML = `
//           ${cards([
//             {
//               label: "Score",
//               value: `${r.score}/${r.total_questions}`,
//               icon: "notebook-pen"
//             },
//             {
//               label: "Percentage",
//               value: `${pct(r.percentage)}%`,
//               icon: "target"
//             },
//             {
//               label: "Correct answers",
//               value: r.correct_answers,
//               icon: "circle-check"
//             }
//           ])}

//           <article
//             class="card"
//             style="margin-top:24px"
//           >
//             <h3>${esc(r.performance)}</h3>

//             ${progress(r.percentage)}
//           </article>
//         `;

//         render();

//         toast("Aptitude test completed.");

//       } catch (e) {
//         toast(e.message, "error");
//       }
//     };

//   } catch (e) {
//     toast(e.message, "error");
//   }
// }
// async function aptitudeHistory() {
//   let d = await api("/aptitude-history"),
//     h = d.history;
//   let best = Math.max(...h.map((x) => x.percentage), 0),
//     avg = h.length ? h.reduce((a, x) => a + x.percentage, 0) / h.length : 0;
//   shell(
//     "aptitude-history",
//     "Aptitude history",
//     `${cards([
//       { label: "Total attempts", value: h.length, icon: "history" },
//       { label: "Best score", value: pct(best) + "%", icon: "trophy" },
//       { label: "Average", value: pct(avg) + "%", icon: "chart-line" },
//     ])}<div class="grid" style="margin-top:24px"><article class="card span-6"><h3>Score progress</h3>${chart(
//       "aptTrend",
//       "line",
//       [...h].reverse().map((_, i) => "Attempt " + (i + 1)),
//       [...h].reverse().map((x) => x.percentage),
//       "Percentage",
//     )}</article><article class="card span-6"><h3>Test history</h3>${table(h, [
//       ["date", "Date"],
//       ["score", "Score"],
//       ["percentage", "Percentage"],
//       ["performance", "Performance"],
//     ])}</article></div>`,
//   );
// }
// async function eligibility() {
//   let pr = await api("/student/profile");
//   shell(
//     "eligibility",
//     "Company eligibility",
//     `<article class="card"><p class="muted">Check your current profile against each company’s placement requirements.</p><div class="form-grid" style="margin-top:20px"><div class="field"><label>Company</label><select id="company">${["TCS", "Infosys", "Wipro", "Accenture", "Capgemini", "Tech Mahindra", "Cognizant"].map((x) => `<option>${x}</option>`)}</select></div><div style="align-self:end"><button id="checkCompany" class="btn btn-primary">Check eligibility</button></div></div></article><div id="eligibilityResult" style="margin-top:24px"></div>`,
//   );
//   $("#checkCompany").onclick = async () => {
//     try {
//       let r = await api("/company-eligibility", {
//         method: "POST",
//         body: JSON.stringify({ company: $("#company").value }),
//       });
//       $("#eligibilityResult").innerHTML =
//         `<article class="card"><span class="badge ${r.eligible ? "success" : "danger"}">${icon(r.eligible ? "circle-check" : "circle-x")} ${r.eligible ? "Eligible" : "Not eligible yet"} for ${esc(r.company)}</span><h3 style="margin-top:20px">Requirements</h3>${r.conditions.map((x) => `<p class="badge ${x.status ? "success" : "danger"}">${icon(x.status ? "check" : "x")} ${esc(x.requirement)}</p>`).join("<br>")}</article>`;
//       render();
//     } catch (e) {
//       toast(e.message, "error");
//     }
//   };
// }
// async function leaderboard() {
//   let d = await api("/leaderboard"),
//     l = d.leaderboard;
//   shell(
//     "leaderboard",
//     "Student leaderboard",
//     `<div class="podium">${l
//       .slice(0, 3)
//       .map(
//         (x) =>
//           `<article class="card"><span class="eyebrow">Rank #${x.rank}</span><h2>${esc(x.name)}</h2><div class="metric-value">${x.overall_score}</div><p class="muted">Overall score</p></article>`,
//       )
//       .join(
//         "",
//       )}</div><article class="card" style="margin-top:24px"><h3>Complete ranking</h3>${table(
//       l,
//       [
//         ["rank", "Rank"],
//         ["name", "Student"],
//         ["career_score", "Career score"],
//         ["mock_score", "Mock interview"],
//         ["placement_probability", "Placement probability"],
//         ["overall_score", "Overall"],
//       ],
//     )}</article>`,
//   );
// }
// function certificate() {
//   shell(
//     "certificate",
//     "Certificate generator",
//     `<article class="card"><p class="muted">Complete a mock interview or aptitude test to unlock a signed achievement certificate.</p><div class="form-grid"><div class="field"><label>Achievement</label><select id="certType"><option>AI Mock Interview Completion</option><option>Online Aptitude Test Completion</option></select></div><div style="align-self:end"><button id="downloadCert" class="btn btn-primary">${icon("download")} Generate & download</button></div></div></article><article class="card" style="margin-top:24px"><div class="certificate"><span>CampusAI</span><h2>Certificate of achievement</h2><p>This certificate is proudly presented to</p><h2>${esc(user.name)}</h2><p>for successfully completing a CampusAI career development milestone.</p><p>Recognized by CampusAI</p></div></article>`,
//   );
//   $("#downloadCert").onclick = () => {
//     location.href =
//       "/api/certificate?type=" + encodeURIComponent($("#certType").value);
//   };
// }
// async function faculty() {
//   let d = await api("/faculty/dashboard"),
//     s = d.stats;
//   shell(
//     "faculty",
//     "Faculty dashboard",
//     `${cards([
//       { label: "Registered students", value: d.students.length, icon: "users" },
//       { label: "Predictions", value: s.predictions, icon: "target" },
//       { label: "Avg. career score", value: pct(s.career_score), icon: "award" },
//       {
//         label: "Avg. placement",
//         value: pct(s.placement_probability) + "%",
//         icon: "trending-up",
//       },
//     ])}<div class="grid" style="margin-top:24px"><article class="card span-7"><h3>Registered students</h3>${table(
//       d.students,
//       [
//         ["id", "ID"],
//         ["name", "Name"],
//         ["email", "Email"],
//       ],
//     )}</article><article class="card span-5"><h3>Interview overview</h3>${table(
//       d.interviews,
//       [
//         ["student", "Student"],
//         ["track", "Track"],
//         ["score", "Score"],
//       ],
//     )}</article></div>`,
//   );
// }
// async function analytics() {
//   let d = await api("/analytics");
//   shell(
//     "analytics",
//     "Analytics dashboard",
//     `${cards([
//       { label: "Students", value: d.counts.students, icon: "users" },
//       { label: "Faculty", value: d.counts.faculty, icon: "graduation-cap" },
//       { label: "Admins", value: d.counts.admin, icon: "shield-check" },
//       { label: "Predictions", value: d.counts.predictions, icon: "target" },
//     ])}<div class="grid" style="margin-top:24px"><article class="card span-6"><h3>Career score trend</h3>${chart(
//       "analyticsTrend",
//       "line",
//       d.predictions.map((x) => x.date),
//       d.predictions.map((x) => x.career_score),
//       "Career score",
//     )}</article><article class="card span-6"><h3>Placement probability</h3>${chart(
//       "analyticsBar",
//       "bar",
//       d.predictions.map((x) => "#" + x.student_id),
//       d.predictions.map((x) => x.placement_probability),
//       "Placement %",
//     )}</article></div>`,
//   );
// }
// async function reportPage() {
//   let d = await api("/placement-report"),
//     r = d.records;
//   shell(
//     "placement-report",
//     "Placement report",
//     `${cards([
//       { label: "Students", value: r.length, icon: "users" },
//       {
//         label: "Avg career score",
//         value: pct(
//           r.reduce((a, x) => a + (x.career_score || 0), 0) / (r.length || 1),
//         ),
//         icon: "award",
//       },
//       {
//         label: "Avg placement",
//         value:
//           pct(
//             r.reduce((a, x) => a + (x.placement_probability || 0), 0) /
//               (r.length || 1),
//           ) + "%",
//         icon: "target",
//       },
//     ])}<article class="card" style="margin-top:24px"><h3>Placement records</h3>${table(
//       r,
//       [
//         ["name", "Student"],
//         ["email", "Email"],
//         ["career_score", "Career score"],
//         ["placement_probability", "Placement %"],
//         ["status", "Status"],
//         ["recommended_role", "Role"],
//         ["date", "Date"],
//       ],
//     )}</article>`,
//   );
// }
// async function mockAnalytics() {
//   let d = await api("/mock-analytics"),
//     r = d.records;
//   shell(
//     "mock-analytics",
//     "Mock interview analytics",
//     `${cards([
//       { label: "Total interviews", value: r.length, icon: "messages-square" },
//       {
//         label: "Average score",
//         value: pct(r.reduce((a, x) => a + (x.score || 0), 0) / (r.length || 1)),
//         icon: "chart-line",
//       },
//     ])}<div class="grid" style="margin-top:24px"><article class="card span-6"><h3>Interview scores</h3>${chart(
//       "mockBar",
//       "bar",
//       r.map((x) => x.student),
//       r.map((x) => x.score),
//       "Score",
//     )}</article><article class="card span-6"><h3>Interview records</h3>${table(
//       r,
//       [
//         ["student", "Student"],
//         ["track", "Track"],
//         ["score", "Score"],
//         ["date", "Date"],
//       ],
//     )}</article></div>`,
//   );
// }
// async function chatHistory() {
//   let d = await api("/chat-history");
//   shell(
//     "chat-history",
//     "Chat history",
//     `<article class="card"><h3>Student conversations</h3>${table(d.history, [
//       ["student", "Student"],
//       ["question", "Question"],
//       ["answer", "Assistant response"],
//       ["date", "Date"],
//     ])}</article>`,
//   );
// }
// async function admin() {
//   let d = await api("/admin/dashboard");
//   shell(
//     "admin",
//     "Admin dashboard",
//     `${cards([
//       { label: "Students", value: d.counts.students, icon: "users" },
//       { label: "Faculty", value: d.counts.faculty, icon: "graduation-cap" },
//       { label: "Admins", value: d.counts.admin, icon: "shield-check" },
//       { label: "Predictions", value: d.counts.predictions, icon: "target" },
//     ])}<article class="card" style="margin-top:24px"><div class="table-tools"><h3>User management</h3><button class="btn btn-primary" id="addUser">${icon("user-plus")} Add user</button></div><div id="users">${userTable(d.users)}</div></article>`,
//   );
//   $("#addUser").onclick = () => userModal();
//   $$("[data-edit]").forEach(
//     (x) =>
//       (x.onclick = () =>
//         userModal(JSON.parse(decodeURIComponent(x.dataset.edit)))),
//   );
//   $$("[data-delete]").forEach(
//     (x) =>
//       (x.onclick = async () => {
//         if (confirm("Delete this user?")) {
//           await api("/admin/users/" + x.dataset.delete, { method: "DELETE" });
//           toast("User deleted.");
//           admin();
//         }
//       }),
//   );
// }
// function userTable(users) {
//   return `<div class="table-wrap"><table><thead><tr><th>Name</th><th>Email</th><th>Role</th><th></th></tr></thead><tbody>${users.map((u) => `<tr><td>${esc(u.name)}</td><td>${esc(u.email)}</td><td><span class="pill">${esc(u.role)}</span></td><td><button class="btn btn-ghost" data-edit="${encodeURIComponent(JSON.stringify(u))}">${icon("pencil")}</button><button class="btn btn-ghost" data-delete="${u.id}">${icon("trash-2")}</button></td></tr>`).join("")}</tbody></table></div>`;
// }
// function userModal(u) {
//   let edit = !!u;
//   document.body.insertAdjacentHTML(
//     "beforeend",
//     `<div class="modal-backdrop" id="modal"><form class="card modal" id="userForm"><h2>${edit ? "Edit" : "Add"} user</h2><div class="field" style="margin-top:18px"><label>Name</label><input id="uName" value="${esc(u?.name || "")}" required></div><div class="field" style="margin-top:14px"><label>Email</label><input id="uEmail" type="email" value="${esc(u?.email || "")}" required></div>${!edit ? `<div class="field" style="margin-top:14px"><label>Password</label><input id="uPassword" type="password" required></div>` : ""}<div class="field" style="margin-top:14px"><label>Role</label><select id="uRole">${["student", "faculty", "admin"].map((r) => `<option ${u?.role === r ? "selected" : ""}>${r}</option>`).join("")}</select></div><div class="actions" style="justify-content:flex-end;margin-top:22px"><button type="button" class="btn btn-secondary" id="cancel">Cancel</button><button class="btn btn-primary">Save user</button></div></form></div>`,
//   );
//   $("#cancel").onclick = () => $("#modal").remove();
//   $("#userForm").onsubmit = async (e) => {
//     e.preventDefault();
//     try {
//       let x = {
//         name: $("#uName").value,
//         email: $("#uEmail").value,
//         role: $("#uRole").value,
//       };
//       if (!edit) x.password = $("#uPassword").value;
//       await api(edit ? "/admin/users/" + u.id : "/admin/users", {
//         method: edit ? "PUT" : "POST",
//         body: JSON.stringify(x),
//       });
//       $("#modal").remove();
//       toast("User saved.");
//       admin();
//     } catch (e) {
//       toast(e.message, "error");
//     }
//   };
//   render();
// }
// function toggleTheme() {
//   let t = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
//   document.documentElement.dataset.theme = t;
//   localStorage.theme = t;
// }
// async function logout() {
//   await api("/auth/logout", { method: "POST" });
//   user = null;
//   location.hash = "#/login";
// }
// const routes = {
//   dashboard,
//   placement: placementForm,
//   "skill-gap": skillGap,
//   career,
//   "mock-interview": mockInterview,
//   resume,
//   chatbot,
//   roadmap,
//   leaderboard,
//   aptitude,
//   "aptitude-history": aptitudeHistory,
//   eligibility,
//   certificate,
//   faculty,
//   analytics,
//   "placement-report": reportPage,
//   "mock-analytics": mockAnalytics,
//   "chat-history": chatHistory,
//   admin,
// };
// async function router() {
//   let page = location.hash.replace("#/", "") || "";
//   if (!user) {
//     try {
//       user = (await api("/auth/me")).user;
//     } catch {}
//   }
//   if (!user) {
//     return page === "register"
//       ? authPage("register")
//       : page === "login"
//         ? authPage("login")
//         : landing();
//   }
//   if (!page || page === "login" || page === "register")
//     page =
//       user.role === "student"
//         ? "dashboard"
//         : user.role === "faculty"
//           ? "faculty"
//           : "admin";
//   try {
//     if (!routes[page]) throw Error("Page not found");
//     await routes[page]();
//   } catch (e) {
//     shell(
//       page,
//       "Unable to load",
//       `<article class="card empty"><h3>Something needs attention</h3><p>${esc(e.message)}</p></article>`,
//     );
//     toast(e.message, "error");
//   }
// }
// document.documentElement.dataset.theme = localStorage.theme || "dark";
// window.addEventListener("hashchange", router);
// router();

// // Render a title-cased label for navigation and interface headings.
// function titleCase(value) {
//   const lowerCaseWords = new Set([
//     "a",
//     "an",
//     "and",
//     "of",
//     "to",
//     "the",
//     "in",
//     "for",
//   ]);
//   const acronyms = new Map([
//     ["ai", "AI"],
//     ["api", "API"],
//     ["campusai", "CampusAI"],
//     ["cgpa", "CGPA"],
//     ["id", "ID"],
//     ["pdf", "PDF"],
//     ["sql", "SQL"],
//     ["ui", "UI"],
//     ["ux", "UX"],
//   ]);

//   return String(value)
//     .split(" ")
//     .map((word, index) => {
//       const normalized = word.toLowerCase();

//       if (acronyms.has(normalized)) {
//         return acronyms.get(normalized);
//       }

//       if (index > 0 && lowerCaseWords.has(normalized)) {
//         return normalized;
//       }

//       return normalized.charAt(0).toUpperCase() + normalized.slice(1);
//     })
//     .join(" ");
// }

// // Render the shell with consistent navigation labels and breadcrumbs.
// shell = function shell(page, title, content) {
//   charts.forEach((chartInstance) => chartInstance.destroy());
//   charts = [];

//   const groups = nav[user.role] || [];
//   const displayTitle = titleCase(title);

//   app.innerHTML = `
//     <div class="shell">
//       <aside class="sidebar" id="sidebar">
//         <a href="#/dashboard" class="brand">
//           ${icon("graduation-cap")}
//           CampusAI
//         </a>
//         <nav aria-label="Primary navigation">
//           ${groups
//             .map(
//               ([group, entries]) => `
//             <div class="nav-label">${titleCase(group)}</div>
//             ${entries
//               .map(
//                 (entry) => `
//               <a
//                 class="nav-item ${page === entry[0] ? "active" : ""}"
//                 href="#/${entry[0]}"
//               >
//                 ${icon(entry[2])}
//                 <span>${titleCase(entry[1])}</span>
//               </a>
//             `,
//               )
//               .join("")}
//           `,
//             )
//             .join("")}
//         </nav>
//         <div class="side-footer">
//           <div class="user-chip">
//             <span class="avatar">${esc(user.name[0])}</span>
//             <span>
//               <strong>${esc(user.name)}</strong><br>
//               <small>${titleCase(user.role)}</small>
//             </span>
//           </div>
//           <div class="actions" style="justify-content:space-between;margin-top:10px">
//             <button class="btn btn-ghost" id="theme" aria-label="Toggle theme">
//               ${icon("moon")}
//             </button>
//             <button class="btn btn-ghost" id="logout" aria-label="Sign out">
//               ${icon("log-out")}
//             </button>
//           </div>
//         </div>
//       </aside>
//       <main class="main">
//         <header class="topbar">
//           <div>
//             <button class="btn btn-ghost mobile-menu" id="menu" aria-label="Open navigation">
//               ${icon("menu")}
//             </button>
//             <h1 style="font-size:1.8rem">${displayTitle}</h1>
//             <p>
//               <a href="#/${user.role === "student" ? "dashboard" : user.role === "faculty" ? "faculty" : "admin"}">CampusAI</a>
//               /
//               ${displayTitle}
//             </p>
//           </div>
//           <span class="pill">${icon("bell")} Ready</span>
//         </header>
//         <section class="content">${content}</section>
//       </main>
//     </div>
//   `;

//   $("#logout").onclick = logout;
//   $("#theme").onclick = toggleTheme;

//   const menu = $("#menu");

//   if (menu) {
//     menu.onclick = () => $("#sidebar").classList.toggle("open");
//   }

//   render();
// };

// // Render authentication with an explicit Student, Faculty, or Admin role choice.
// authPage = function authPage(type) {
//   const isRegister = type === "register";
//   let selectedRole = "student";

//   const roleControl = `
//     <div class="field" style="margin-top:14px">
//       <label>I Am Signing In As</label>
//       <div class="role-control" role="tablist" aria-label="Account role">
//         <button class="role-option active" data-role="student" type="button" role="tab">
//           ${icon("graduation-cap")} Student
//         </button>
//         <button class="role-option" data-role="faculty" type="button" role="tab">
//           ${icon("briefcase")} Faculty
//         </button>
//         <button class="role-option" data-role="admin" type="button" role="tab">
//           ${icon("shield")} Admin
//         </button>
//       </div>
//     </div>
//   `;

//   app.innerHTML = `
//     <div class="landing">
//       <nav class="public-nav">
//         <a href="#/" class="brand">${icon("graduation-cap")} CampusAI</a>
//         <button class="btn btn-ghost" id="theme" aria-label="Toggle theme">${icon("moon")}</button>
//       </nav>
//       <section style="padding:40px 20px">
//         <form class="card" id="authForm" style="max-width:420px;margin:auto">
//           <span class="eyebrow">${isRegister ? "Get Started" : "Welcome Back"}</span>
//           <h1 style="font-size:2rem;margin-top:8px">
//             ${isRegister ? "Create Your Account" : "Sign In to CampusAI"}
//           </h1>
//           <p class="muted">
//             ${isRegister ? "Your personalized placement journey starts here." : "Pick up right where your career work left off."}
//           </p>
//           ${
//             isRegister
//               ? `
//             <div class="field">
//               <label for="name">Full Name</label>
//               <input id="name" required>
//             </div>
//           `
//               : ""
//           }
//           ${roleControl}
//           <div class="field" style="margin-top:14px">
//             <label for="email">Email</label>
//             <input id="email" type="email" required>
//           </div>
//           <div class="field" style="margin-top:14px">
//             <label for="password">Password</label>
//             <div class="password-row" style="position:relative">
//               <input id="password" type="password" required style="padding-right:44px">
//               <button type="button" class="btn btn-ghost" id="togglePassword" aria-label="Show password" style="position:absolute;right:4px;top:50%;transform:translateY(-50%);padding:6px">
//                 ${icon("eye")}
//               </button>
//             </div>
//           </div>
//           <button class="btn btn-primary" style="width:100%;margin-top:22px">
//             ${isRegister ? "Create Account" : "Sign In"}
//             ${icon("arrow-right")}
//           </button>
//           <p class="muted" style="text-align:center">
//             ${
//               isRegister
//                 ? 'Already registered? <a href="#/login" style="color:var(--color-primary)">Sign In</a>'
//                 : 'New to CampusAI? <a href="#/register" style="color:var(--color-primary)">Create an Account</a>'
//             }
//           </p>
//         </form>
//       </section>
//     </div>
//   `;

//   $("#theme").onclick = toggleTheme;

//   $$("[data-role]").forEach((button) => {
//     button.onclick = () => {
//       selectedRole = button.dataset.role;
//       $$("[data-role]").forEach((option) =>
//         option.classList.toggle("active", option === button),
//       );
//     };
//   });

//   $("#togglePassword").onclick = () => {
//     const passwordInput = $("#password");
//     const toggleButton = $("#togglePassword");
//     const isHidden = passwordInput.type === "password";

//     passwordInput.type = isHidden ? "text" : "password";
//     toggleButton.innerHTML = icon(isHidden ? "eye-off" : "eye");
//     toggleButton.setAttribute(
//       "aria-label",
//       isHidden ? "Hide password" : "Show password",
//     );
//     render();
//   };

//   $("#authForm").onsubmit = async (event) => {
//     event.preventDefault();

//     try {
//       if (isRegister) {
//         await api("/auth/register", {
//           method: "POST",
//           body: JSON.stringify({
//             name: $("#name").value,
//             email: $("#email").value,
//             password: $("#password").value,
//             role: selectedRole,
//           }),
//         });

//         toast("Registration Successful. Sign In to Continue.");
//         location.hash = "#/login";
//         return;
//       }

//       const response = await api("/auth/login", {
//         method: "POST",
//         body: JSON.stringify({
//           email: $("#email").value,
//           password: $("#password").value,
//           role: selectedRole,
//         }),
//       });

//       if (response.user.role !== selectedRole) {
//         await api("/auth/logout", { method: "POST" });
//         throw Error(
//           `This account is registered as ${titleCase(response.user.role)}. Please select the correct role and try again.`,
//         );
//       }

//       user = response.user;
//       location.hash = `#/${user.role === "student" ? "dashboard" : user.role === "faculty" ? "faculty" : "admin"}`;
//     } catch (error) {
//       toast(error.message, "error");
//     }
//   };

//   render();
// };

// // Render a Chart.js chart using the active corporate-blue theme color.
// chart = function chart(id, type, labels, data, label = "Score") {
//   setTimeout(() => {
//     const canvas = $(`#${id}`);

//     if (!canvas) {
//       return;
//     }

//     const styles = getComputedStyle(document.documentElement);
//     const primary = styles.getPropertyValue("--color-primary").trim();
//     const accent = styles.getPropertyValue("--color-accent").trim();

//     charts.push(
//       new Chart(canvas, {
//         type,
//         data: {
//           labels,
//           datasets: [
//             {
//               label,
//               data,
//               borderColor: primary,
//               backgroundColor:
//                 type === "line"
//                   ? `${primary}25`
//                   : [primary, accent, "#B45309", "#1D4ED8"],
//               fill: type === "line",
//               tension: 0.35,
//             },
//           ],
//         },
//         options: {
//           responsive: true,
//           maintainAspectRatio: false,
//           plugins: {
//             legend: {
//               display: type !== "line",
//             },
//           },
//         },
//       }),
//     );
//   }, 0);

//   return `<div class="chart-box"><canvas id="${id}"></canvas></div>`;
// };

// // Route between public and role-protected SPA pages with a lightweight skeleton.
// router = async function router() {
//   const page = location.hash.replace("#/", "") || "";

//   app.innerHTML = `
//     <main class="main" style="margin-left:0;width:100%">
//       <div class="grid">
//         <div class="skeleton span-3"></div>
//         <div class="skeleton span-3"></div>
//         <div class="skeleton span-3"></div>
//         <div class="skeleton span-3"></div>
//         <div class="skeleton span-12"></div>
//       </div>
//     </main>
//   `;

//   if (!user) {
//     try {
//       user = (await api("/auth/me")).user;
//     } catch {
//       user = null;
//     }
//   }

//   if (!user) {
//     if (page === "register") {
//       authPage("register");
//       return;
//     }

//     if (page === "login") {
//       authPage("login");
//       return;
//     }

//     landing();
//     return;
//   }

//   const resolvedPage =
//     !page || page === "login" || page === "register"
//       ? user.role === "student"
//         ? "dashboard"
//         : user.role === "faculty"
//           ? "faculty"
//           : "admin"
//       : page;

//   try {
//     if (!routes[resolvedPage]) {
//       throw Error("Page not found");
//     }

//     await routes[resolvedPage]();
//   } catch (error) {
//     shell(
//       resolvedPage,
//       "Unable to Load",
//       `
//       <article class="card empty">
//         <h3>Something Needs Attention</h3>
//         <p>${esc(error.message)}</p>
//       </article>
//     `,
//     );
//     toast(error.message, "error");
//   }
// };

// // Require an explicit confirmation before final submissions that cannot be undone.
// document.addEventListener(
//   "submit",
//   (event) => {
//     const form = event.target;
//     const confirmationMessages = {
//       answerForm: "Submit your interview answers for scoring?",
//       aptForm:
//         "Submit your aptitude test? Your current answers will be finalized.",
//     };
//     const message = confirmationMessages[form.id];

//     if (!message || form.dataset.confirmed === "true") {
//       return;
//     }

//     event.preventDefault();
//     event.stopImmediatePropagation();

//     if (window.confirm(message)) {
//       form.dataset.confirmed = "true";
//       form.requestSubmit();
//     }
//   },
//   true,
// );

// // Normalize interface labels without changing descriptive body copy.
// render = function render() {
//   lucide.createIcons();

//   const labelSelectors = [
//     "h1",
//     "h2",
//     "h3",
//     "button",
//     ".nav-label",
//     ".metric-label",
//     ".field > label",
//     "th",
//   ];

//   $$(labelSelectors.join(",")).forEach((element) => {
//     const textNodes = [...element.childNodes].filter(
//       (node) => node.nodeType === Node.TEXT_NODE,
//     );

//     textNodes.forEach((node) => {
//       const text = node.textContent.trim();

//       if (text) {
//         node.textContent = ` ${titleCase(text)} `;
//       }
//     });
//   });
// };

// // Show a complete read-only transcript for a selected student's conversation.
// function showConversation(studentName, messages) {
//   const transcript = messages
//     .map(
//       (message) => `
//     <div class="message me">${esc(message.question)}</div>
//     <div class="message bot">
//       <div>${esc(message.answer)}</div>
//       <div class="conversation-meta">${esc(message.date)}</div>
//     </div>
//   `,
//     )
//     .join("");

//   document.body.insertAdjacentHTML(
//     "beforeend",
//     `
//     <div class="modal-backdrop" id="conversationModal">
//       <section class="card modal conversation-modal" role="dialog" aria-modal="true">
//         <div class="table-tools">
//           <div>
//             <span class="eyebrow">Student Conversation</span>
//             <h2>${esc(studentName)}</h2>
//           </div>
//           <button class="btn btn-ghost" id="closeConversation" aria-label="Close conversation">
//             ${icon("x")}
//           </button>
//         </div>
//         <div class="messages">${transcript}</div>
//       </section>
//     </div>
//   `,
//   );

//   const modal = $("#conversationModal");
//   const close = () => modal.remove();

//   $("#closeConversation").onclick = close;
//   modal.onclick = (event) => {
//     if (event.target === modal) {
//       close();
//     }
//   };

//   render();
// }

// // Render grouped chat history with clickable student rows.
// chatHistory = async function chatHistory() {
//   const response = await api("/chat-history");
//   const conversations = Object.groupBy(
//     response.history,
//     ({ student }) => student,
//   );
//   const rows = Object.entries(conversations)
//     .map(
//       ([student, messages]) => `
//     <tr class="conversation-row" data-student="${encodeURIComponent(student)}">
//       <td>${esc(student)}</td>
//       <td>${esc(messages.at(-1).question)}</td>
//       <td>${esc(messages.at(-1).date)}</td>
//       <td><span class="pill">${messages.length} Messages</span></td>
//     </tr>
//   `,
//     )
//     .join("");

//   shell(
//     "chat-history",
//     "Chat History",
//     `
//     <article class="card">
//       <div class="table-tools">
//         <div>
//           <h3>Student Conversations</h3>
//           <p class="muted">Select a student to view their complete conversation.</p>
//         </div>
//       </div>
//       ${
//         rows
//           ? `
//         <div class="table-wrap">
//           <table>
//             <thead>
//               <tr>
//                 <th>Student</th>
//                 <th>Latest Question</th>
//                 <th>Last Activity</th>
//                 <th>Messages</th>
//               </tr>
//             </thead>
//             <tbody>${rows}</tbody>
//           </table>
//         </div>
//       `
//           : `
//         <div class="empty">
//           <h3>No Conversations Yet</h3>
//           <p>Student chatbot conversations will appear here.</p>
//         </div>
//       `
//       }
//     </article>
//   `,
//   );

//   $$(".conversation-row").forEach((row) => {
//     row.onclick = () => {
//       const student = decodeURIComponent(row.dataset.student);
//       showConversation(student, conversations[student]);
//     };
//     row.tabIndex = 0;
//     row.onkeydown = (event) => {
//       if (event.key === "Enter" || event.key === " ") {
//         event.preventDefault();
//         row.click();
//       }
//     };
//   });
// };

// // Point the existing route table at the refined conversation view.
// routes["chat-history"] = chatHistory;

// // Animate numeric dashboard values after a view has rendered.
// function animateMetrics() {
//   $$(".metric-value").forEach((element) => {
//     if (element.dataset.animated === "true") {
//       return;
//     }

//     const source = element.textContent.trim();
//     const match = source.match(/^(-?\d+(?:\.\d+)?)(.*)$/);

//     if (!match) {
//       return;
//     }

//     element.dataset.animated = "true";
//     const target = Number(match[1]);
//     const suffix = match[2];
//     const startedAt = performance.now();
//     const duration = 800;

//     const tick = (now) => {
//       const progress = Math.min((now - startedAt) / duration, 1);
//       const eased = 1 - (1 - progress) ** 3;
//       const value = target * eased;
//       const display = Number.isInteger(target)
//         ? Math.round(value)
//         : value.toFixed(1);

//       element.textContent = `${display}${suffix}`;

//       if (progress < 1) {
//         requestAnimationFrame(tick);
//       }
//     };

//     requestAnimationFrame(tick);
//   });

//   $$(".progress").forEach((element) => {
//     requestAnimationFrame(() => element.classList.add("is-animated"));
//   });
// }

// // Render icons, normalized labels, and motion-enhanced dashboard values.
// render = function render() {
//   lucide.createIcons();

//   const labelSelectors = [
//     "h1",
//     "h2",
//     "h3",
//     "button",
//     ".nav-label",
//     ".metric-label",
//     ".field > label",
//     "th",
//   ];

//   $$(labelSelectors.join(",")).forEach((element) => {
//     const textNodes = [...element.childNodes].filter(
//       (node) => node.nodeType === Node.TEXT_NODE,
//     );

//     textNodes.forEach((node) => {
//       const text = node.textContent.trim();

//       if (text) {
//         node.textContent = ` ${titleCase(text)} `;
//       }
//     });
//   });

//   animateMetrics();
//   $("#appLoading")?.classList.add("is-hidden");
// };

// // Display a non-blocking toast with an animated lifetime indicator.
// toast = function toast(message, type = "ok") {
//   const toastElement = document.createElement("div");
//   toastElement.className = `toast ${type === "error" ? "error" : "ok"}`;
//   toastElement.textContent = message;
//   $("#toasts").append(toastElement);

//   window.setTimeout(() => {
//     toastElement.style.opacity = "0";
//     toastElement.style.transform = "translateX(18px)";
//     window.setTimeout(() => toastElement.remove(), 180);
//   }, 4000);
// };

// // Add an inline pending state to actions while preserving API request contracts.
// async function motionApi(path, options = {}) {
//   const activeElement = document.activeElement;
//   const button =
//     activeElement instanceof HTMLButtonElement
//       ? activeElement
//       : activeElement?.closest?.("button");
//   const shouldIndicateLoading =
//     button && options.method && options.method !== "GET";
//   const originalLabel = shouldIndicateLoading ? button.innerHTML : "";

//   if (shouldIndicateLoading) {
//     button.disabled = true;
//     button.classList.add("is-loading");
//     button.innerHTML = "Processing…";
//   }

//   try {
//     const isFormData = options.body instanceof FormData;
//     const headers = isFormData
//       ? options.headers || {}
//       : { "Content-Type": "application/json", ...(options.headers || {}) };
//     const response = await fetch(`/api${path}`, { ...options, headers });
//     const isJson = (response.headers.get("content-type") || "").includes(
//       "json",
//     );
//     const payload = isJson ? await response.json() : response;

//     if (!response.ok) {
//       throw Error(payload.error || "Something went wrong.");
//     }

//     return payload;
//   } finally {
//     if (shouldIndicateLoading && button.isConnected) {
//       button.disabled = false;
//       button.classList.remove("is-loading");
//       button.innerHTML = originalLabel;
//       render();
//     }
//   }
// }




const app = document.querySelector("#app");
let user = null,
  charts = [];
const $ = (s, p = document) => p.querySelector(s);
const esc = (s) =>
  String(s ?? "").replace(
    /[&<>"']/g,
    (m) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[
        m
      ],
  );
const api = async (path, opt = {}) => {
  let headers =
    opt.body instanceof FormData
      ? opt.headers || {}
      : { "Content-Type": "application/json", ...(opt.headers || {}) };
  let r = await fetch("/api" + path, { ...opt, headers });
  let d = (r.headers.get("content-type") || "").includes("json")
    ? await r.json()
    : r;
  if (!r.ok) throw Error(d.error || "Something went wrong.");
  return d;
};
function toast(msg, type = "ok") {
  let e = document.createElement("div");
  e.className = "toast " + (type === "error" ? "error" : "ok");
  e.textContent = msg;
  $("#toasts").append(e);
  setTimeout(() => e.remove(), 4000);
}
function icon(name) {
  return `<i data-lucide="${name}"></i>`;
}
function render() {
  lucide.createIcons();
  initReveals();
  initTilt();
}

/* === Scroll-triggered reveal animations (slide up/down/left/right/zoom/fade) === */
function initReveals(root = document) {
  let els = root.querySelectorAll(".reveal:not(.in-view)");
  if (!els.length) return;
  if (!window.__campusaiRevealObserver) {
    window.__campusaiRevealObserver = new IntersectionObserver(
      (entries, obs) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("in-view");
            obs.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.15, rootMargin: "0px 0px -60px 0px" },
    );
  }
  els.forEach((el) => window.__campusaiRevealObserver.observe(el));
}

/* === 3D pointer-tilt for feature/role/why/step/team/tech cards ===
   Rotates the card toward the cursor in real 3D (perspective + rotateX/Y)
   with a light-glare highlight that tracks the pointer. === */
function initTilt(root = document) {
  if (window.matchMedia?.("(prefers-reduced-motion: reduce)").matches) return;
  if (!window.matchMedia?.("(hover: hover) and (pointer: fine)").matches)
    return;

  const selector =
    ".feature-card, .role-card, .why-card, .step-card, .team-card, .tech-stack-card";

  root.querySelectorAll(selector).forEach((el) => {
    if (el.dataset.tiltReady) return;
    el.dataset.tiltReady = "true";

    // The card's mount-in animation (slide/zoom) holds the `transform`
    // property until it finishes; free it up afterwards so the 3D tilt
    // transform can take over.
    const settle = () => {
      el.style.animation = "none";
    };
    el.addEventListener("animationend", settle, { once: true });
    setTimeout(settle, 900);

    el.addEventListener("pointermove", (event) => {
      const rect = el.getBoundingClientRect();
      const px = (event.clientX - rect.left) / rect.width;
      const py = (event.clientY - rect.top) / rect.height;
      const rotateY = (px - 0.5) * 16;
      const rotateX = (0.5 - py) * 16;

      el.classList.add("tilting");
      el.style.transform = `perspective(900px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateY(-4px)`;
      el.style.setProperty("--mx", `${px * 100}%`);
      el.style.setProperty("--my", `${py * 100}%`);
    });

    el.addEventListener("pointerleave", () => {
      el.classList.remove("tilting");
      el.style.transform =
        "perspective(900px) rotateX(0deg) rotateY(0deg) translateY(0)";
    });
  });
}

/* === Top progress bar shown on every route/page load === */
function showRouteLoader() {
  let el = document.getElementById("routeLoader");
  if (!el) return;
  el.classList.remove("done");
  void el.offsetWidth;
  el.classList.add("active");
}
function hideRouteLoader() {
  let el = document.getElementById("routeLoader");
  if (!el) return;
  el.classList.add("done");
  setTimeout(() => el.classList.remove("active", "done"), 300);
}
function pct(v) {
  return Math.round(Number(v || 0));
}
function progress(v) {
  let c = v >= 80 ? "good" : v >= 50 ? "mid" : "";
  return `<div class="progress ${c}"><span style="width:${Math.min(100, pct(v))}%"></span></div>`;
}
function cards(items) {
  return `<div class="grid">${items.map((x) => `<article class="card metric span-3"><div class="metric-icon">${icon(x.icon || "bar-chart-3")}</div><div class="metric-value">${esc(x.value)}</div><div class="metric-label">${esc(x.label)}</div></article>`).join("")}</div>`;
}
function table(records, cols) {
  if (!records?.length)
    return '<div class="empty">No records available yet.</div>';
  return `<div class="table-wrap"><table><thead><tr>${cols.map((c) => `<th>${esc(c[1])}</th>`).join("")}</tr></thead><tbody>${records.map((r) => `<tr>${cols.map((c) => `<td>${esc(r[c[0]])}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
}
function chart(id, type, labels, data, label = "Score") {
  setTimeout(() => {
    let c = $("#" + id);
    if (c)
      charts.push(
        new Chart(c, {
          type,
          data: {
            labels,
            datasets: [
              {
                label,
                data,
                borderColor: "#4F46E5",
                backgroundColor:
                  type === "line"
                    ? "#4f46e525"
                    : ["#4F46E5", "#14B8A6", "#D97706", "#2563EB"],
                fill: type === "line",
                tension: 0.35,
              },
            ],
          },
          options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: type !== "line" } },
          },
        }),
      );
  }, 0);
  return `<div class="chart-box"><canvas id="${id}"></canvas></div>`;
}
const nav = {
  student: [
    [
      "Overview",
      [
        ["dashboard", "Dashboard", "layout-dashboard"],
        ["leaderboard", "Leaderboard", "trophy"],
      ],
    ],
    [
      "Predictions",
      [
        ["placement", "Placement prediction", "target"],
        ["skill-gap", "Skill gap analyzer", "sparkles"],
        ["career", "Career recommendation", "briefcase"],
      ],
    ],
    [
      "Growth tools",
      [
        ["mock-interview", "AI mock interview", "messages-square"],
        ["resume", "Resume analyzer", "file-search"],
        ["chatbot", "Career assistant", "bot"],
        ["roadmap", "Placement roadmap", "map"],
        ["aptitude", "Aptitude test", "notebook-pen"],
        ["aptitude-history", "Aptitude history", "line-chart"],
        ["eligibility", "Company eligibility", "building-2"],
        ["certificate", "Certificates", "award"],
      ],
    ],
  ],
  faculty: [
    [
      "Overview",
      [
        ["faculty", "Faculty dashboard", "layout-dashboard"],
        ["leaderboard", "Leaderboard", "trophy"],
      ],
    ],
    [
      "Reports",
      [
        ["chat-history", "Chat history", "message-circle"],
        ["analytics", "Analytics", "chart-no-axes-combined"],
        ["placement-report", "Placement report", "file-bar-chart"],
        ["mock-analytics", "Interview analytics", "chart-column"],
      ],
    ],
  ],
  admin: [
    [
      "Overview",
      [
        ["admin", "Admin dashboard", "layout-dashboard"],
        ["leaderboard", "Leaderboard", "trophy"],
      ],
    ],
    [
      "Reports",
      [
        ["chat-history", "Chat history", "message-circle"],
        ["analytics", "Analytics", "chart-no-axes-combined"],
        ["placement-report", "Placement report", "file-bar-chart"],
        ["mock-analytics", "Interview analytics", "chart-column"],
      ],
    ],
  ],
};
function shell(page, title, content) {
  charts.forEach((x) => x.destroy());
  charts = [];
  let groups = nav[user.role] || [];
  app.innerHTML = `<div class="shell"><aside class="sidebar" id="sidebar"><a href="#/dashboard" class="brand">${icon("graduation-cap")} CampusAI</a><nav>${groups.map((g) => `<div class="nav-label">${g[0]}</div>${g[1].map((n) => `<a class="nav-item ${page === n[0] ? "active" : ""}" href="#/${n[0]}">${icon(n[2])}<span>${n[1]}</span></a>`).join("")}`).join("")}</nav><div class="side-footer"><div class="user-chip"><span class="avatar">${esc(user.name[0])}</span><span><strong>${esc(user.name)}</strong><br><small>${esc(user.role)}</small></span></div><div class="actions" style="justify-content:space-between;margin-top:10px"><button class="btn btn-ghost" id="theme">${icon("moon")}</button><button class="btn btn-ghost" id="logout">${icon("log-out")}</button></div></div></aside><main class="main"><header class="topbar"><div><button class="btn btn-ghost mobile-menu" id="menu">${icon("menu")}</button><h1 style="font-size:1.8rem">${title}</h1><p>CampusAI / ${title}</p></div><span class="pill">${icon("bell")} Ready</span></header><section class="content">${content}</section></main></div>`;
  $("#logout").onclick = async (e) => {
    let btn = e.currentTarget;
    btn.classList.add("is-loading");
    btn.disabled = true;
    try {
      await logout();
    } catch (err) {
      toast(err.message, "error");
      btn.classList.remove("is-loading");
      btn.disabled = false;
    }
  };
  $("#theme").onclick = toggleTheme;
  let m = $("#menu");
  if (m) m.onclick = () => $("#sidebar").classList.toggle("open");
  render();
}

/* === Shared public nav / footer for landing / about / services === */
const publicLinks = [
  ["", "Home"],
  ["services", "Services"],
  ["about", "About Us"],
];

function publicNav(active) {
  return `<nav class="public-nav" id="publicNav">
    <a href="#/" class="brand">${icon("graduation-cap")} CampusAI</a>
    <div class="nav-links">${publicLinks
      .map(
        ([href, label]) =>
          `<a class="nav-link ${active === href ? "active" : ""}" href="#/${href}">${label}</a>`,
      )
      .join("")}</div>
    <div class="actions">
      <button class="btn btn-ghost" id="theme" aria-label="Toggle theme">${icon("moon")}</button>
      <a class="btn btn-secondary nav-signin" href="#/login">Sign in</a>
      <a class="btn btn-primary nav-cta" href="#/register">Get started ${icon("arrow-right")}</a>
      <button class="btn btn-ghost nav-toggle" id="navToggle" aria-label="Open menu" aria-expanded="false">${icon("menu")}</button>
    </div>
    <div class="nav-drawer" id="navDrawer">${publicLinks
      .map(
        ([href, label]) =>
          `<a class="nav-drawer-link ${active === href ? "active" : ""}" href="#/${href}">${label}</a>`,
      )
      .join(
        "",
      )}<a class="btn btn-secondary" href="#/login">Sign in</a><a class="btn btn-primary" href="#/register">Get started ${icon("arrow-right")}</a></div>
  </nav>`;
}

function publicFooter() {
  const year = new Date().getFullYear();
  const cols = [
    [
      "Product",
      [
        ["#/services", "Services"],
        ["#/about", "About Us"],
        ["#/register", "Create account"],
        ["#/login", "Sign in"],
      ],
    ],
    [
      "Platform",
      [
        ["#/services", "Placement prediction"],
        ["#/services", "AI mock interviews"],
        ["#/services", "Resume analyzer"],
        ["#/services", "Aptitude practice"],
      ],
    ],
    [
      "Get started",
      [
        ["#/register", "For students"],
        ["#/register", "For faculty"],
        ["#/register", "For admins"],
      ],
    ],
  ];
  return `<footer class="site-footer">
    <div class="footer-top">
      <div class="footer-brand">
        <a href="#/" class="brand">${icon("graduation-cap")} CampusAI</a>
        <p>Your career command center — turning academic profile, skill development and practice into a clear, focused placement plan.</p>
      </div>
      <div class="footer-cols">${cols
        .map(
          ([title, links]) =>
            `<div class="footer-col"><h4>${title}</h4>${links.map(([href, label]) => `<a href="${href}">${label}</a>`).join("")}</div>`,
        )
        .join("")}</div>
    </div>
    <div class="footer-bottom">
      <p>© ${year} CampusAI. Built by Rehan Urunkar &amp; Ganpat Jadhav.</p>
      <p class="muted">Placement prediction, practice and progress tracking — under one roof.</p>
    </div>
  </footer>`;
}

/* === Small helpers shared by the public marketing pages === */
function wirePublicNav() {
  let t = $("#theme");
  if (t) t.onclick = toggleTheme;
  let nt = $("#navToggle"),
    nd = $("#navDrawer");
  if (nt && nd)
    nt.onclick = () => {
      let open = nd.classList.toggle("open");
      nt.classList.toggle("active", open);
      nt.setAttribute("aria-expanded", open ? "true" : "false");
    };
  window.onscroll = () => {
    let pn = $("#publicNav");
    if (pn) pn.classList.toggle("scrolled", window.scrollY > 8);
  };
  window.onscroll();
}

function wireFaq() {
  document.querySelectorAll(".faq-q").forEach((btn) => {
    btn.onclick = () => btn.parentElement.classList.toggle("open");
  });
}

/* === Ambient 3D cubes floating in the hero (pure CSS 3D transforms) === */
function hero3d() {
  const cube = (cls) =>
    `<div class="cube3d ${cls}"><div class="cube3d-face front"></div><div class="cube3d-face back"></div><div class="cube3d-face right"></div><div class="cube3d-face left"></div><div class="cube3d-face top"></div><div class="cube3d-face bottom"></div></div>`;
  return `<div class="hero-3d" aria-hidden="true">${cube("cube3d-a")}${cube("cube3d-b")}${cube("cube3d-c")}</div>`;
}

/* === Developer spotlight modal (about page team cards) === */
function teamModal(name, photo) {
  document.body.insertAdjacentHTML(
    "beforeend",
    `
    <div class="modal-backdrop" id="teamModal">
      <section class="card modal team-modal" role="dialog" aria-modal="true" aria-label="${esc(name)}">
        <button class="btn btn-ghost team-modal-close" id="closeTeamModal" aria-label="Close">${icon("x")}</button>
        <div class="team-modal-avatar"><img src="${photo}" alt="${esc(name)}"></div>
        <h2>${esc(name)}</h2>
        <p class="team-role muted">Developer</p>
      </section>
    </div>
  `,
  );

  const modal = $("#teamModal");
  const onKey = (event) => {
    if (event.key === "Escape") close();
  };
  const close = () => {
    modal.remove();
    document.removeEventListener("keydown", onKey);
  };

  $("#closeTeamModal").onclick = close;
  modal.onclick = (event) => {
    if (event.target === modal) close();
  };
  document.addEventListener("keydown", onKey);

  render();
}

function landing() {
  const highlights = [
    [
      "target",
      "Placement prediction",
      "ML-driven readiness score and placement probability, updated as your profile grows.",
    ],
    [
      "sparkles",
      "Skill gap analysis",
      "Priority recommendations that show exactly what to work on next.",
    ],
    [
      "briefcase",
      "Career recommendation",
      "Roles matched to your strongest skills and interests.",
    ],
    [
      "messages-square",
      "AI mock interviews",
      "Track-specific practice questions with instant, actionable feedback.",
    ],
    [
      "file-search",
      "Resume analyzer",
      "Upload a PDF resume and get a skill and gap breakdown in seconds.",
    ],
    [
      "map",
      "Placement roadmap",
      "A week-by-week plan built around your weakest areas.",
    ],
  ];

  const steps = [
    [
      "user-plus",
      "Create your profile",
      "Sign up and tell CampusAI about your branch, CGPA and skills.",
    ],
    [
      "radar",
      "Get your readiness score",
      "An instant placement prediction plus a prioritized skill-gap list.",
    ],
    [
      "dumbbell",
      "Practice with purpose",
      "Mock interviews, aptitude tests and a resume review sharpen you up.",
    ],
    [
      "trending-up",
      "Track your momentum",
      "Watch your score climb on the leaderboard and your roadmap.",
    ],
  ];

  const roles = [
    [
      "graduation-cap",
      "Students",
      "Predictions, mock interviews, resume analysis, aptitude practice and a personal roadmap — all in one dashboard.",
      "#/register",
      "Get started as a student",
    ],
    [
      "presentation",
      "Faculty",
      "A live view of student progress, interview performance and chat activity across your class.",
      "#/register",
      "Get started as faculty",
    ],
    [
      "shield-check",
      "Admins",
      "Manage users, monitor platform-wide analytics and export placement reports.",
      "#/register",
      "Get started as admin",
    ],
  ];

  const stats = [
    ["18+", "AI-powered modules"],
    ["10", "ML & rule-based engines"],
    ["3", "Role-based dashboards"],
    ["100%", "Campus-to-career coverage"],
  ];

  const why = [
    [
      "shield-check",
      "Built on real signals",
      "Predictions and recommendations are grounded in your actual academic and practice data, not guesswork.",
    ],
    [
      "gauge",
      "Actionable, not just numbers",
      "Every score comes with a clear next step — a skill to close, a topic to revise, an interview to try.",
    ],
    [
      "layers",
      "One place for everything",
      "Predictions, practice, resume review and progress tracking live under a single roof instead of five different tools.",
    ],
  ];

  const faqs = [
    [
      "Who is CampusAI for?",
      "Students preparing for placements, faculty tracking student readiness, and admins managing the whole placement pipeline.",
    ],
    [
      "Is there a cost to use it?",
      "CampusAI is a campus placement tool built to run on your own institution's deployment.",
    ],
    [
      "How is my placement probability calculated?",
      "A machine-learning classification model trained on academic and skill data — see exactly which factors go into it on the About page.",
    ],
    [
      "Can faculty see individual student progress?",
      "Yes — the faculty dashboard shows student progress, interview performance and chat activity for guidance and mentoring.",
    ],
  ];

  app.innerHTML = `<div class="landing">
    ${publicNav("")}
    <section class="hero">
      ${hero3d()}
      <div class="hero-inner">
        <span class="eyebrow">Your career command center</span>
        <h1>Move from campus to career with clarity.</h1>
        <p>CampusAI turns your academic profile, skill development and practice into a focused, data-driven placement plan — so you always know your next step.</p>
        <div class="actions">
          <a class="btn btn-primary btn-lg" href="#/register">Build your roadmap ${icon("arrow-right")}</a>
          <a class="btn btn-secondary btn-lg" href="#/login">I already have an account</a>
        </div>
        <div class="hero-trust">${icon("check-circle-2")} Built for your campus &nbsp;•&nbsp; ${icon("check-circle-2")} No credit card &nbsp;•&nbsp; ${icon("check-circle-2")} Set up in minutes</div>
      </div>
    </section>

    <section class="feature-wrap">
      <div class="feature-grid">${highlights
        .map(
          (x) =>
            `<article class="card feature-card"><div class="metric-icon">${icon(x[0])}</div><h3>${x[1]}</h3><p>${x[2]}</p></article>`,
        )
        .join("")}</div>
    </section>

    <section class="section-band">
      <div class="section-inner">
        <span class="eyebrow reveal reveal-fade">How it works</span>
        <h2 class="reveal reveal-up">Four steps to placement-ready.</h2>
        <div class="steps-row">${steps
          .map(
            (s, i) =>
              `<article class="card step-card reveal ${i % 2 ? "reveal-right" : "reveal-left"}" style="--rd:${i * 70}ms"><span class="step-num">0${i + 1}</span><div class="metric-icon">${icon(s[0])}</div><h3>${s[1]}</h3><p>${s[2]}</p></article>`,
          )
          .join("")}</div>
      </div>
    </section>

    <section class="section-band alt">
      <div class="section-inner">
        <span class="eyebrow reveal reveal-fade">Built for every role</span>
        <h2 class="reveal reveal-up">One platform, three points of view.</h2>
        <div class="roles-grid">${roles
          .map(
            (r, i) =>
              `<article class="card role-card reveal reveal-zoom" style="--rd:${i * 90}ms"><div class="metric-icon">${icon(r[0])}</div><h3>${r[1]}</h3><p>${r[2]}</p><a class="btn btn-secondary" href="${r[3]}">${r[4]} ${icon("arrow-right")}</a></article>`,
          )
          .join("")}</div>
      </div>
    </section>

    <section class="stats-band">
      <div class="section-inner stats-grid">${stats
        .map(
          (s, i) =>
            `<div class="stat-card reveal reveal-up" style="--rd:${i * 80}ms"><strong>${s[0]}</strong><span>${s[1]}</span></div>`,
        )
        .join("")}</div>
    </section>

    <section class="section-band">
      <div class="section-inner">
        <span class="eyebrow reveal reveal-fade">Why CampusAI</span>
        <h2 class="reveal reveal-up">Guidance you can actually act on.</h2>
        <div class="why-grid">${why
          .map(
            (w, i) =>
              `<article class="card why-card reveal ${i === 1 ? "reveal-down" : "reveal-up"}" style="--rd:${i * 80}ms"><div class="metric-icon">${icon(w[0])}</div><h3>${w[1]}</h3><p>${w[2]}</p></article>`,
          )
          .join("")}</div>
      </div>
    </section>

    <section class="section-band alt">
      <div class="section-inner narrow">
        <span class="eyebrow reveal reveal-fade">FAQ</span>
        <h2 class="reveal reveal-up">Good to know.</h2>
        <div class="faq-list">${faqs
          .map(
            (f, i) =>
              `<div class="faq-item reveal reveal-up" style="--rd:${i * 60}ms"><button class="faq-q">${f[0]} <span>${icon("chevron-down")}</span></button><div class="faq-a"><p>${f[1]}</p></div></div>`,
          )
          .join("")}</div>
      </div>
    </section>

    <section class="cta-banner">
      <div class="cta-inner reveal reveal-zoom">
        <h2>Ready to build your placement roadmap?</h2>
        <p>Create your free profile and get your first readiness score in minutes.</p>
        <div class="actions">
          <a class="btn btn-primary btn-lg" href="#/register">Create your account ${icon("arrow-right")}</a>
          <a class="btn btn-secondary btn-lg" href="#/services">Explore all features</a>
        </div>
      </div>
    </section>

    ${publicFooter()}
  </div>`;
  wirePublicNav();
  wireFaq();
  render();
}

/* === About page: mission, vision, developers === */
function about() {
  const team = [
    ["Rehan Urunkar", "/images/rehan.png"],
    ["Ganpat Jadhav", "/images/ganapat.png"],
  ];

  const algorithms = [
    ["Placement Prediction", "Machine learning classification model"],
    ["Career Score", "Rule-based scoring"],
    ["AI Mock Interview", "Keyword-based text evaluation"],
    ["Online Aptitude Test", "Rule-based MCQ evaluation"],
    ["Company Eligibility", "Rule-based eligibility checking"],
    ["Skill Gap Analysis", "Rule-based comparison"],
    ["Career Recommendation", "Rule-based recommendation"],
    ["Random Interview Questions", "Random selection"],
    ["Certificate Generator", "Rule-based verification + PDF generation"],
    ["Placement Roadmap", "Rule-based recommendation"],
  ];

  const stack = [
    ["layout-template", "Frontend", ["HTML, CSS, JavaScript", "Chart.js for data visualization", "Lucide for icons"]],
    ["server", "Backend", ["Python", "Flask (REST API)", "Session-based authentication"]],
    ["database", "Database", ["SQLite (sqlite3)", "Tables: users, students, predictions, mock_interviews, aptitude_results, certificates"]],
    ["brain-circuit", "Machine Learning", ["scikit-learn", "Pandas", "NumPy"]],
    ["file-text", "PDF Generation", ["ReportLab — used for the certificate generator and student reports"]],
    ["wrench", "Development Tools", ["Visual Studio Code", "Python", "Git / GitHub"]],
  ];

  app.innerHTML = `<div class="landing">
    ${publicNav("about")}
    <section class="hero" style="padding-bottom:60px">
      ${hero3d()}
      <div class="hero-inner">
        <span class="eyebrow">About CampusAI</span>
        <h1>Built by students, for students.</h1>
        <p>We're on a mission to make every campus-to-career transition clear, data-driven and achievable.</p>
      </div>
    </section>
    <section class="feature-wrap">
      <div class="mission-grid">
        <article class="card">
          <div class="metric-icon">${icon("target")}</div>
          <h3>Our mission</h3>
          <p class="muted">To give every student a clear, personalized picture of their placement readiness, and a practical plan to close the gap between where they are and where they want to be.</p>
        </article>
        <article class="card">
          <div class="metric-icon">${icon("telescope")}</div>
          <h3>Our vision</h3>
          <p class="muted">A campus where AI-driven career guidance is as normal a part of student life as lectures and labs, so no one walks into placement season unprepared.</p>
        </article>
      </div>

      <div style="margin-top:48px">
        <span class="eyebrow">The team</span>
        <h2 style="margin-top:8px">Developers</h2>
        <div class="team-grid" style="margin-top:24px">
          ${team
            .map(
              ([name, photo]) => `<article class="card team-card">
              <div class="team-avatar"><img src="${photo}" alt="${name}" loading="lazy"></div>
              <h3>${name}</h3>
              <p class="team-role">Developer</p>
            </article>`,
            )
            .join("")}
        </div>
      </div>

      <div style="margin-top:48px">
        <span class="eyebrow">Under the hood</span>
        <h2 style="margin-top:8px">Algorithms used</h2>
        <article class="card tech-table" style="margin-top:24px">
          ${table(
            algorithms.map(([feature, method]) => ({ feature, method })),
            [
              ["feature", "Feature"],
              ["method", "Algorithm / Method"],
            ],
          )}
        </article>
      </div>

      <div style="margin-top:48px">
        <span class="eyebrow">Built with</span>
        <h2 style="margin-top:8px">Technologies used</h2>
        <div class="tech-stack-grid" style="margin-top:24px">
          ${stack
            .map(
              ([ic, title, points]) => `<article class="card tech-stack-card">
              <div class="metric-icon">${icon(ic)}</div>
              <h3>${title}</h3>
              <ul>${points.map((p) => `<li>${p}</li>`).join("")}</ul>
            </article>`,
            )
            .join("")}
        </div>
      </div>
    </section>
    ${publicFooter()}
  </div>`;
  wirePublicNav();
  $$(".team-card").forEach((card, index) => {
    const [name, photo] = team[index];
    card.tabIndex = 0;
    card.setAttribute("role", "button");
    card.setAttribute("aria-label", `View ${name}`);
    card.onclick = () => teamModal(name, photo);
    card.onkeydown = (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        card.click();
      }
    };
  });
  render();
}

/* === Services page: pulled from CampusAI's full module list === */
function services() {
  const items = [
    ["target", "Placement Prediction", "ML-driven readiness score and placement probability."],
    ["sparkles", "Skill Gap Analyzer", "Priority recommendations based on your profile."],
    ["briefcase", "Career Recommendation", "Roles matched to your strongest skills."],
    ["messages-square", "AI Mock Interview", "Practice with track-specific questions and instant feedback."],
    ["file-search", "Resume Analyzer", "Upload a PDF resume for skill and gap analysis."],
    ["bot", "AI Career Chatbot", "Ask career questions anytime."],
    ["map", "Placement Roadmap", "A weekly plan built from your weak areas."],
    ["notebook-pen", "Online Aptitude Test", "Timed practice across quant, verbal and reasoning."],
    ["line-chart", "Aptitude History", "Track your test scores over time."],
    ["building-2", "Company Eligibility", "Check your profile against company requirements."],
    ["trophy", "Student Leaderboard", "See how you rank against your peers."],
    ["award", "Certificate Generator", "Download signed certificates for completed milestones."],
    ["layout-dashboard", "Faculty Dashboard", "Faculty view of student progress and interviews."],
    ["shield-check", "Admin Dashboard", "User management and platform-wide counts."],
    ["chart-no-axes-combined", "Analytics", "Trends across predictions and scores."],
    ["file-bar-chart", "Placement Report", "Exportable placement records."],
    ["chart-column", "Mock Interview Analytics", "Aggregate interview performance."],
    ["message-circle", "Chat History", "Review student chatbot conversations."],
  ];
  app.innerHTML = `<div class="landing">
    ${publicNav("services")}
    <section class="hero" style="padding-bottom:60px">
      ${hero3d()}
      <div class="hero-inner">
        <span class="eyebrow">What we offer</span>
        <h1>Everything you need to get placement ready.</h1>
        <p>From predictions to practice, CampusAI covers the full journey from campus to career.</p>
      </div>
    </section>
    <section class="feature-wrap">
      <div class="feature-grid" style="grid-template-columns:repeat(3,1fr)">
        ${items
          .map(
            ([ic, title, desc]) =>
              `<article class="card feature-card"><div class="metric-icon">${icon(ic)}</div><h3>${title}</h3><p>${desc}</p></article>`,
          )
          .join("")}
      </div>
    </section>
    ${publicFooter()}
  </div>`;
  wirePublicNav();
  render();
}

function authPage(type) {
  let register = type === "register";
  const year = new Date().getFullYear();
  app.innerHTML = `<div class="landing auth-landing">
    ${publicNav("")}
    <section class="auth-section">
      <form class="card auth-card" id="authForm">
        <span class="eyebrow">${register ? "Get started" : "Welcome back"}</span>
        <h1 style="font-size:2rem;margin-top:8px">${register ? "Create your account" : "Sign in to CampusAI"}</h1>
        <p class="muted">${register ? "Your personalized placement journey starts here." : "Pick up right where your career work left off."}</p>
        ${register ? `<div class="field"><label for="name">Full name</label><input id="name" required></div>` : ""}
        <div class="field" style="margin-top:14px"><label for="email">Email</label><input id="email" type="email" required></div>
        <div class="field" style="margin-top:14px"><label for="password">Password</label><input id="password" type="password" required></div>
        ${register ? `<div class="field" style="margin-top:14px"><label for="role">I am a</label><select id="role"><option value="student">Student</option><option value="faculty">Faculty</option><option value="admin">Admin</option></select></div>` : ""}
        <button class="btn btn-primary btn-lg" id="authSubmit" style="width:100%;margin-top:22px">${register ? "Create account" : "Sign in"} ${icon("arrow-right")}</button>
        <p class="muted" style="text-align:center">${register ? 'Already registered? <a href="#/login" style="color:var(--color-primary)">Sign in</a>' : 'New to CampusAI? <a href="#/register" style="color:var(--color-primary)">Create an account</a>'}</p>
      </form>
      <p class="auth-footnote">© ${year} CampusAI — built for your placement journey.</p>
    </section>
  </div>`;
  wirePublicNav();
  $("#authForm").onsubmit = async (e) => {
    e.preventDefault();
    let btn = $("#authSubmit");
    btn.classList.add("is-loading");
    btn.disabled = true;
    try {
      if (register) {
        await api("/auth/register", {
          method: "POST",
          body: JSON.stringify({
            name: $("#name").value,
            email: $("#email").value,
            password: $("#password").value,
            role: $("#role").value,
          }),
        });
        toast("Registration successful. Sign in to continue.");
        location.hash = "#/login";
      } else {
        let d = await api("/auth/login", {
          method: "POST",
          body: JSON.stringify({
            email: $("#email").value,
            password: $("#password").value,
          }),
        });
        user = d.user;
        location.hash =
          "#/" +
          (user.role === "student"
            ? "dashboard"
            : user.role === "faculty"
              ? "faculty"
              : "admin");
      }
    } catch (e) {
      toast(e.message, "error");
    } finally {
      btn.classList.remove("is-loading");
      btn.disabled = false;
    }
  };
  render();
}
async function dashboard() {
  let d = await api("/student/dashboard");
  let latest = d.latest || {},
    hist = d.history || [],
    p = pct(latest.placement_probability);
  shell(
    "dashboard",
    "Student dashboard",
    !d.latest
      ? `<article class="card empty">${icon("target")}<h3>Start with a placement prediction</h3><p>Complete your profile to unlock your readiness dashboard.</p><a class="btn btn-primary" href="#/placement">Make prediction</a></article>`
      : `${cards([
          {
            label: "Career score",
            value: `${latest.career_score}/100`,
            icon: "award",
          },
          { label: "Placement probability", value: `${p}%`, icon: "target" },
          {
            label: "Recommended role",
            value: latest.recommended_role,
            icon: "briefcase",
          },
        ])}<div class="grid" style="margin-top:24px"><article class="card span-8"><h3>Career score trend</h3>${chart(
          "careerTrend",
          "line",
          hist.map((x) => x.created_at),
          hist.map((x) => x.career_score),
          "Career score",
        )}</article><article class="card span-4"><h3>Placement readiness</h3><div class="gauge" style="--value:${p}"><strong>${p}%</strong></div>${progress(p)}<p class="muted">${p >= 80 ? "Excellent — you are placement ready." : p >= 60 ? "Good progress. A few skills can make the difference." : "Focus on fundamentals to reduce placement risk."}</p></article><article class="card span-12"><div class="table-tools"><h3>Prediction history</h3><a class="btn btn-secondary" href="/api/report">${icon("download")} PDF report</a></div>${table(
          hist,
          [
            ["created_at", "Date"],
            ["career_score", "Career score"],
            ["placement_probability", "Placement probability"],
          ],
        )}</article></div>`,
  );
}
function placementForm() {
  let fields = [
    ["cgpa", "CGPA", "number", 7.5, 0, 10, 0.1],
    ["attendance", "Attendance (%)", "number", 80, 0, 100, 1],
    ["backlogs", "Backlogs", "number", 0, 0, 10, 1],
    ["programming_skill", "Programming skill", "range", 7, 1, 10, 1],
    ["aptitude_score", "Aptitude score", "range", 70, 0, 100, 1],
    ["communication_skill", "Communication skill", "range", 7, 1, 10, 1],
    ["problem_solving_skill", "Problem solving skill", "range", 7, 1, 10, 1],
    ["projects", "Projects", "number", 2, 0, 10, 1],
    ["certifications", "Certifications", "number", 1, 0, 10, 1],
    ["hackathons", "Hackathons", "number", 0, 0, 10, 1],
  ];
  shell(
    "placement",
    "Placement prediction",
    `<article class="card"><p class="muted">Enter the same academic and skill inputs used by your current CampusAI profile.</p><form id="placementForm" class="form-grid" style="margin-top:20px">${fields.map((f) => `<div class="field"><label>${f[1]}</label><div class="range-row"><input id="${f[0]}" type="${f[2]}" value="${f[3]}" min="${f[4]}" max="${f[5]}" step="${f[6]}"><span class="pill" data-out="${f[0]}">${f[3]}</span></div></div>`).join("")}<div class="field"><label>Internship</label><select id="internship"><option>Yes</option><option selected>No</option></select></div><div style="align-self:end"><button class="btn btn-primary">${icon("sparkles")} Predict placement</button></div></form></article><div id="predictionResult" style="margin-top:24px"></div>`,
  );
  $$("input[type=range]").forEach(
    (x) => (x.oninput = () => ($(`[data-out=${x.id}]`).textContent = x.value)),
  );
  $("#placementForm").onsubmit = async (e) => {
    e.preventDefault();
    try {
      let d = {};
      fields.forEach((x) => (d[x[0]] = Number($("#" + x[0]).value)));
      d.internship = $("#internship").value;
      let r = await api("/predict-placement", {
        method: "POST",
        body: JSON.stringify(d),
      });
      $("#predictionResult").innerHTML =
        `<article class="card"><span class="badge ${r.status === "Placed" ? "success" : "danger"}">${icon(r.status === "Placed" ? "circle-check" : "circle-x")} ${r.status === "Placed" ? "Placement ready" : "Not ready yet"}</span><h2 style="margin-top:12px">${r.career_score}/100 career score</h2><p class="muted">${r.recommended_role} is your current recommended role.</p>${progress(r.probability)}<strong>${r.probability.toFixed(2)}% placement probability</strong></article>`;
      render();
      toast("Placement prediction generated.");
    } catch (e) {
      toast(e.message, "error");
    }
  };
}
const $$ = (s, p = document) => [...p.querySelectorAll(s)];
function quickForm(page, title, fields, endpoint, key, renderResult) {
  shell(
    page,
    title,
    `<article class="card"><form id="toolForm" class="form-grid">${fields.map((f) => `<div class="field"><label>${f[1]}</label><input id="${f[0]}" type="range" min="${f[2]}" max="${f[3]}" value="${f[4]}"><span class="pill" data-out="${f[0]}">${f[4]}</span></div>`).join("")}<div style="align-self:end"><button class="btn btn-primary">${icon("sparkles")} Analyze</button></div></form></article><div id="toolResult" style="margin-top:24px"></div>`,
  );
  $$("input").forEach(
    (x) => (x.oninput = () => ($(`[data-out=${x.id}]`).textContent = x.value)),
  );
  $("#toolForm").onsubmit = async (e) => {
    e.preventDefault();
    try {
      let d = {};
      fields.forEach((f) => (d[f[0]] = Number($("#" + f[0]).value)));
      let r = await api(endpoint, { method: "POST", body: JSON.stringify(d) });
      $("#toolResult").innerHTML = renderResult(r[key]);
      render();
    } catch (e) {
      toast(e.message, "error");
    }
  };
}
function skillGap() {
  let f = [
    ["cgpa", "CGPA", 0, 10, 7.5],
    ["attendance", "Attendance", 0, 100, 80],
    ["communication_skill", "Communication", 1, 10, 7],
    ["programming_skill", "Programming", 1, 10, 7],
    ["problem_solving", "Problem solving", 1, 10, 7],
    ["aptitude", "Aptitude", 0, 100, 70],
    ["projects", "Projects", 0, 20, 1],
    ["certifications", "Certifications", 0, 20, 0],
    ["hackathons", "Hackathons", 0, 20, 0],
    ["backlogs", "Backlogs", 0, 10, 0],
  ];
  quickForm(
    "skill-gap",
    "AI skill gap analyzer",
    f,
    "/skill-gap",
    "recommendations",
    (a) =>
      a?.length
        ? `<div class="grid">${a.map((x) => `<article class="card priority ${x.priority} span-4"><span class="badge ${x.priority === "High" ? "danger" : x.priority === "Medium" ? "warning" : "pill"}">${x.priority} priority</span><h3 style="margin-top:14px">${esc(x.title)}</h3><p class="muted">${esc(x.description)}</p></article>`).join("")}</div>`
        : '<article class="card empty">No major skill gaps were found — excellent work.</article>',
  );
}
function career() {
  let f = [
    ["programming_skill", "Programming", 1, 10, 7],
    ["communication_skill", "Communication", 1, 10, 7],
    ["aptitude", "Aptitude score", 0, 100, 70],
    ["problem_solving", "Problem solving", 1, 10, 7],
  ];
  quickForm(
    "career",
    "Career recommendation",
    f,
    "/career-recommendation",
    "careers",
    (a) =>
      `<div class="grid">${a.map((x) => `<article class="card span-4"><div class="metric-icon">${icon("briefcase")}</div><h3>${esc(x.role)}</h3><p class="muted">Recommended skill focus</p><div class="actions" style="justify-content:flex-start;margin-top:16px">${x.skills.map((s) => `<span class="pill">${esc(s)}</span>`).join("")}</div></article>`).join("")}</div>`,
  );
}
function mockInterview() {
  shell(
    "mock-interview",
    "AI mock interview",
    `<article class="card" id="mockSetup"><div class="form-grid"><div class="field"><label>Interview track</label><select id="track"><option>Python</option><option>Java</option><option>Web Development</option><option>Data Analyst</option></select></div><div class="field"><label>Questions</label><select id="count"><option value="3">3 questions</option><option value="5" selected>5 questions</option></select></div></div><button class="btn btn-primary" id="startMock" style="margin-top:20px">${icon("play")} Start interview</button></article><div id="interview"></div>`,
  );
  $("#startMock").onclick = async () => {
    try {
      let d = await api("/mock-interview/start", {
        method: "POST",
        body: JSON.stringify({
          track: $("#track").value,
          count: $("#count").value,
        }),
      });
      $("#interview").innerHTML =
        `<form class="card" id="answerForm" style="margin-top:24px"><span class="eyebrow">${esc(d.track)} track</span><h2>Answer each question thoughtfully</h2>${d.questions.map((q, i) => `<div class="field" style="margin-top:22px"><label>Question ${i + 1}</label><strong>${esc(q.question)}</strong><textarea class="answer" required placeholder="Write your answer…"></textarea></div>`).join("")}<button class="btn btn-primary" style="margin-top:20px">Submit interview</button></form>`;
      $("#answerForm").onsubmit = submitMock;
      render();
    } catch (e) {
      toast(e.message, "error");
    }
  };
}
async function submitMock(e) {
  e.preventDefault();
  try {
    let r = await api("/mock-interview/answer", {
      method: "POST",
      body: JSON.stringify({ answers: $$(".answer").map((x) => x.value) }),
    });
    $("#interview").innerHTML =
      `<article class="card" style="margin-top:24px"><div class="gauge" style="--value:${pct(r.score)}"><strong>${pct(r.score)}%</strong></div><h2 style="text-align:center">Interview complete</h2><p class="muted" style="text-align:center">${esc(r.feedback)}</p><div class="grid"><div class="span-6"><h3>Strengths</h3><p>${r.strengths.map(esc).join("<br>") || "Keep practicing."}</p></div><div class="span-6"><h3>Focus next</h3><p>${r.weaknesses.map(esc).join("<br>") || "None"}</p></div></div></article>`;
    render();
    toast("Interview result saved.");
  } catch (e) {
    toast(e.message, "error");
  }
}
function resume() {
  shell(
    "resume",
    "Resume analyzer",
    `<article class="card"><form id="resumeForm"><label class="dropzone" for="resume" id="dropzone"><div id="dropzoneContent">${icon("upload-cloud")}<h3>Drop your PDF resume here</h3><p>or choose a file, up to 10 MB</p></div><input id="resume" type="file" accept="application/pdf" class="hide"></label><div id="filePreview" class="file-preview hide"></div><button class="btn btn-primary" style="margin-top:20px">Analyze resume</button></form></article><div id="resumeResult" style="margin-top:24px"></div>`,
  );

  let dropzone = $("#dropzone");
  let fileInput = $("#resume");
  let preview = $("#filePreview");
  let previewUrl = null;

  function showPreview(file) {
    if (previewUrl) {
      URL.revokeObjectURL(previewUrl);
      previewUrl = null;
    }
    if (!file) {
      preview.classList.add("hide");
      preview.innerHTML = "";
      dropzone.classList.remove("has-file");
      return;
    }
    let sizeLabel =
      file.size > 1024 * 1024
        ? (file.size / (1024 * 1024)).toFixed(1) + " MB"
        : Math.max(1, Math.round(file.size / 1024)) + " KB";
    let body;
    if (file.type === "application/pdf") {
      previewUrl = URL.createObjectURL(file);
      body = `<embed src="${previewUrl}" type="application/pdf" class="file-preview-frame">`;
    } else {
      body = `<div class="file-preview-generic">${icon("file-text")}</div>`;
    }
    preview.innerHTML = `<div class="file-preview-head"><div class="file-preview-info">${icon("file-check-2")}<div><strong>${esc(file.name)}</strong><span class="muted">${sizeLabel}</span></div></div><button type="button" class="btn btn-ghost" id="removeFile">${icon("x")}</button></div>${body}`;
    preview.classList.remove("hide");
    dropzone.classList.add("has-file");
    render();
    $("#removeFile").onclick = () => {
      fileInput.value = "";
      showPreview(null);
    };
  }

  fileInput.onchange = () => showPreview(fileInput.files[0]);

  ["dragenter", "dragover"].forEach((evt) =>
    dropzone.addEventListener(evt, (e) => {
      e.preventDefault();
      dropzone.classList.add("drag-active");
    }),
  );
  ["dragleave", "drop"].forEach((evt) =>
    dropzone.addEventListener(evt, (e) => {
      e.preventDefault();
      dropzone.classList.remove("drag-active");
    }),
  );
  dropzone.addEventListener("drop", (e) => {
    let file = e.dataTransfer.files[0];
    if (file) {
      fileInput.files = e.dataTransfer.files;
      showPreview(file);
    }
  });

  $("#resumeForm").onsubmit = async (e) => {
    e.preventDefault();
    try {
      let f = new FormData();
      f.append("resume", $("#resume").files[0]);
      let r = await api("/resume/analyze", {
        method: "POST",
        headers: {},
        body: f,
      });
      $("#resumeResult").innerHTML = `${cards([
        { label: "Resume score", value: r.score + "/100", icon: "file-check" },
        { label: "Role match", value: r.job_role, icon: "briefcase" },
      ])}<div class="grid" style="margin-top:24px"><article class="card span-6"><h3>Found skills</h3><p>${r.skills.map((x) => `<span class="pill">${esc(x)}</span>`).join(" ") || "No skills detected."}</p><h3 style="margin-top:20px">Missing skills</h3><p>${r.missing_skills.map((x) => `<span class="badge warning">${esc(x)}</span>`).join(" ") || "None"}</p></article><article class="card span-6"><h3>Suggestions</h3><p>${r.suggestions.map((x) => "• " + esc(x)).join("<br>") || "Your resume looks well-rounded."}</p></article></div>`;
      render();
    } catch (e) {
      toast(e.message, "error");
    }
  };
}
function chatBubble(role, htmlContent) {
  const isBot = role === "bot";
  return `<div class="msg-row ${role}">${
    isBot ? `<div class="msg-avatar bot-avatar">${icon("bot")}</div>` : ""
  }<div class="message ${role}">${htmlContent}</div>${
    isBot ? "" : `<div class="msg-avatar me-avatar">${icon("user")}</div>`
  }</div>`;
}
async function chatbot() {
  let d = await api("/chatbot");
  const suggestions = [
    "Placement Tips",
    "Resume Tips",
    "Interview Tips",
    "Skill Roadmap",
  ];
  shell(
    "chatbot",
    "Career assistant",
    `<article class="card chat">
      <div class="chat-header">
        <div class="msg-avatar bot-avatar lg">${icon("bot")}</div>
        <div>
          <div class="chat-title">CampusAI Assistant</div>
          <div class="chat-status"><span class="status-dot"></span>Online</div>
        </div>
      </div>
      <div class="messages" id="messages">${chatBubble(
        "bot",
        "Hello! I'm your CampusAI Career Assistant. Ask about placements, resumes, interviews or skills.",
      )}${[...d.history]
        .reverse()
        .map(
          (x) =>
            chatBubble("me", esc(x.question)) +
            chatBubble("bot", esc(x.answer)),
        )
        .join("")}</div>
      <div class="chat-suggestions" id="chatSuggestions">${suggestions
        .map((s) => `<button type="button" class="chip-btn">${esc(s)}</button>`)
        .join("")}</div>
      <form class="chat-form" id="chatForm">
        <input id="chatInput" placeholder="Ask about your career…" required autocomplete="off">
        <button class="btn btn-primary" id="chatSend" aria-label="Send message">${icon("send")}</button>
      </form>
    </article>`,
  );
  let box = $("#messages");
  box.scrollTop = box.scrollHeight;

  const sendMessage = async (q) => {
    q = q.trim();
    if (!q) return;
    box.insertAdjacentHTML("beforeend", chatBubble("me", esc(q)));
    box.insertAdjacentHTML(
      "beforeend",
      `<div class="msg-row bot" id="typing"><div class="msg-avatar bot-avatar">${icon("bot")}</div><div class="message bot typing-bubble"><span class="typing-dots"><span></span><span></span><span></span></span></div></div>`,
    );
    render();
    box.scrollTop = box.scrollHeight;
    const sendBtn = $("#chatSend");
    sendBtn.disabled = true;
    sendBtn.classList.add("is-sending");
    try {
      let r = await api("/chatbot", {
        method: "POST",
        body: JSON.stringify({ question: q }),
      });
      $("#typing").outerHTML = chatBubble("bot", esc(r.answer));
      render();
    } catch (e) {
      $("#typing")?.remove();
      toast(e.message, "error");
    } finally {
      sendBtn.disabled = false;
      sendBtn.classList.remove("is-sending");
    }
    box.scrollTop = box.scrollHeight;
  };

  $("#chatForm").onsubmit = async (e) => {
    e.preventDefault();
    let q = $("#chatInput").value;
    $("#chatInput").value = "";
    await sendMessage(q);
  };

  $$(".chip-btn").forEach((btn) => {
    btn.onclick = () => sendMessage(btn.textContent);
  });
}
async function roadmap() {
  let d = await api("/roadmap");
  let p = d.profile;
  if (!p) {
    shell(
      "roadmap",
      "Placement roadmap",
      '<article class="card empty">Complete a placement prediction to generate your roadmap.</article>',
    );
    return;
  }
  shell(
    "roadmap",
    "Placement roadmap",
    `${cards([
      { label: "CGPA", value: p.cgpa, icon: "graduation-cap" },
      {
        label: "Programming",
        value: p.programming_skill + "/10",
        icon: "code-2",
      },
      { label: "Aptitude", value: p.aptitude + "/100", icon: "brain" },
    ])}<article class="card" style="margin-top:24px"><h2>Your current focus</h2><p>${d.weak_areas.length ? d.weak_areas.map((x) => `<span class="badge warning">${esc(x)}</span>`).join(" ") : '<span class="badge success">Your foundation is strong.</span>'}</p><div class="roadmap"><section><h3>Week 1 — Programming</h3><p class="muted">Revise fundamentals, solve five coding problems daily and build confidence in DSA.</p></section><section><h3>Week 2 — SQL & aptitude</h3><p class="muted">Practice quantitative, reasoning and SQL basics for 30 minutes each day.</p></section><section><h3>Week 3 — Projects & communication</h3><p class="muted">Polish a portfolio project, publish it, and practice your self-introduction.</p></section><section><h3>Week 4 — Mock interviews</h3><p class="muted">Run technical and HR practice sessions, review feedback and repeat.</p></section></div></article>`,
  );
}
async function aptitude(selectedCategory = null) {
  try {
    const categoryParam = selectedCategory
      ? `?category=${encodeURIComponent(selectedCategory)}`
      : "";

    const d = await api(`/aptitude-test${categoryParam}`);

    shell(
      "aptitude",
      "Online aptitude test",
      `
      <article class="card">
        <div class="field">
          <label for="category">Category</label>

          <select id="category">
            ${d.categories
              .map(
                (category) =>
                  `<option value="${esc(category)}" ${
                    category === d.category ? "selected" : ""
                  }>
                    ${esc(category)}
                  </option>`,
              )
              .join("")}
          </select>
        </div>

        <button
          class="btn btn-secondary"
          id="newTest"
          type="button"
          style="margin-top:16px"
        >
          ${icon("refresh-cw")} New question set
        </button>
      </article>

      <form
        class="card"
        id="aptForm"
        style="margin-top:24px"
      >
        <h2>${esc(d.category)}</h2>

        ${d.questions
          .map(
            (q, i) => `
              <div
                class="field"
                style="margin-top:20px"
              >
                <label>Question ${i + 1}</label>

                <strong>
                  ${esc(q.question)}
                </strong>

                <select class="apt-answer" required>
                  <option value="" disabled selected>
                    Select your answer
                  </option>

                  ${q.options
                    .map(
                      (option) =>
                        `<option value="${esc(option)}">
                          ${esc(option)}
                        </option>`,
                    )
                    .join("")}
                </select>
              </div>
            `,
          )
          .join("")}

        <button
          class="btn btn-primary"
          type="submit"
          style="margin-top:20px"
        >
          ${icon("send")} Submit aptitude test
        </button>
      </form>

      <div
        id="aptResult"
        style="margin-top:24px"
      ></div>
      `,
    );

    $("#category").onchange = async (event) => {
      const newCategory = event.target.value;
      await aptitude(newCategory);
    };

    $("#newTest").onclick = async () => {
      const currentCategory = $("#category").value;
      await aptitude(currentCategory);
    };

    $("#aptForm").onsubmit = async (e) => {
      e.preventDefault();

      try {
        const answers = $$(".apt-answer").map((select) => select.value);

        const r = await api("/aptitude-test", {
          method: "POST",
          body: JSON.stringify({
            answers: answers,
          }),
        });

        $("#aptResult").innerHTML = `
          ${cards([
            {
              label: "Score",
              value: `${r.score}/${r.total_questions}`,
              icon: "notebook-pen",
            },
            {
              label: "Percentage",
              value: `${pct(r.percentage)}%`,
              icon: "target",
            },
            {
              label: "Correct answers",
              value: r.correct_answers,
              icon: "circle-check",
            },
          ])}

          <article
            class="card"
            style="margin-top:24px"
          >
            <h3>${esc(r.performance)}</h3>

            ${progress(r.percentage)}
          </article>
        `;

        render();

        toast("Aptitude test completed.");
      } catch (e) {
        toast(e.message, "error");
      }
    };
  } catch (e) {
    toast(e.message, "error");
  }
}
async function aptitudeHistory() {
  let d = await api("/aptitude-history"),
    h = d.history;
  let best = Math.max(...h.map((x) => x.percentage), 0),
    avg = h.length ? h.reduce((a, x) => a + x.percentage, 0) / h.length : 0;
  shell(
    "aptitude-history",
    "Aptitude history",
    `${cards([
      { label: "Total attempts", value: h.length, icon: "history" },
      { label: "Best score", value: pct(best) + "%", icon: "trophy" },
      { label: "Average", value: pct(avg) + "%", icon: "chart-line" },
    ])}<div class="grid" style="margin-top:24px"><article class="card span-6"><h3>Score progress</h3>${chart(
      "aptTrend",
      "line",
      [...h].reverse().map((_, i) => "Attempt " + (i + 1)),
      [...h].reverse().map((x) => x.percentage),
      "Percentage",
    )}</article><article class="card span-6"><h3>Test history</h3>${table(h, [
      ["date", "Date"],
      ["score", "Score"],
      ["percentage", "Percentage"],
      ["performance", "Performance"],
    ])}</article></div>`,
  );
}
async function eligibility() {
  let pr = await api("/student/profile");
  shell(
    "eligibility",
    "Company eligibility",
    `<article class="card"><p class="muted">Check your current profile against each company's placement requirements.</p><div class="form-grid" style="margin-top:20px"><div class="field"><label>Company</label><select id="company">${["TCS", "Infosys", "Wipro", "Accenture", "Capgemini", "Tech Mahindra", "Cognizant"].map((x) => `<option>${x}</option>`)}</select></div><div style="align-self:end"><button id="checkCompany" class="btn btn-primary">Check eligibility</button></div></div></article><div id="eligibilityResult" style="margin-top:24px"></div>`,
  );
  $("#checkCompany").onclick = async () => {
    try {
      let r = await api("/company-eligibility", {
        method: "POST",
        body: JSON.stringify({ company: $("#company").value }),
      });
      $("#eligibilityResult").innerHTML =
        `<article class="card"><span class="badge ${r.eligible ? "success" : "danger"}">${icon(r.eligible ? "circle-check" : "circle-x")} ${r.eligible ? "Eligible" : "Not eligible yet"} for ${esc(r.company)}</span><h3 style="margin-top:20px">Requirements</h3>${r.conditions.map((x) => `<p class="badge ${x.status ? "success" : "danger"}">${icon(x.status ? "check" : "x")} ${esc(x.requirement)}</p>`).join("<br>")}</article>`;
      render();
    } catch (e) {
      toast(e.message, "error");
    }
  };
}
async function leaderboard() {
  let d = await api("/leaderboard"),
    l = d.leaderboard;
  shell(
    "leaderboard",
    "Student leaderboard",
    `<div class="podium">${l
      .slice(0, 3)
      .map(
        (x) =>
          `<article class="card"><span class="eyebrow">Rank #${x.rank}</span><h2>${esc(x.name)}</h2><div class="metric-value">${x.overall_score}</div><p class="muted">Overall score</p></article>`,
      )
      .join(
        "",
      )}</div><article class="card" style="margin-top:24px"><h3>Complete ranking</h3>${table(
      l,
      [
        ["rank", "Rank"],
        ["name", "Student"],
        ["career_score", "Career score"],
        ["mock_score", "Mock interview"],
        ["placement_probability", "Placement probability"],
        ["overall_score", "Overall"],
      ],
    )}</article>`,
  );
}
function certificate() {
  shell(
    "certificate",
    "Certificate generator",
    `<article class="card"><p class="muted">Complete a mock interview or aptitude test to unlock a signed achievement certificate.</p><div class="form-grid"><div class="field"><label>Achievement</label><select id="certType"><option>AI Mock Interview Completion</option><option>Online Aptitude Test Completion</option></select></div><div style="align-self:end"><button id="downloadCert" class="btn btn-primary">${icon("download")} Generate & download</button></div></div></article><article class="card" style="margin-top:24px"><div class="certificate"><span>CampusAI</span><h2>Certificate of achievement</h2><p>This certificate is proudly presented to</p><h2>${esc(user.name)}</h2><p>for successfully completing a CampusAI career development milestone.</p><p>Recognized by CampusAI</p></div></article>`,
  );
  $("#downloadCert").onclick = () => {
    location.href =
      "/api/certificate?type=" + encodeURIComponent($("#certType").value);
  };
}
async function faculty() {
  let d = await api("/faculty/dashboard"),
    s = d.stats;
  shell(
    "faculty",
    "Faculty dashboard",
    `${cards([
      { label: "Registered students", value: d.students.length, icon: "users" },
      { label: "Predictions", value: s.predictions, icon: "target" },
      { label: "Avg. career score", value: pct(s.career_score), icon: "award" },
      {
        label: "Avg. placement",
        value: pct(s.placement_probability) + "%",
        icon: "trending-up",
      },
    ])}<div class="grid" style="margin-top:24px"><article class="card span-7"><h3>Registered students</h3>${table(
      d.students,
      [
        ["id", "ID"],
        ["name", "Name"],
        ["email", "Email"],
      ],
    )}</article><article class="card span-5"><h3>Interview overview</h3>${table(
      d.interviews,
      [
        ["student", "Student"],
        ["track", "Track"],
        ["score", "Score"],
      ],
    )}</article></div>`,
  );
}
async function analytics() {
  let d = await api("/analytics");
  shell(
    "analytics",
    "Analytics dashboard",
    `${cards([
      { label: "Students", value: d.counts.students, icon: "users" },
      { label: "Faculty", value: d.counts.faculty, icon: "graduation-cap" },
      { label: "Admins", value: d.counts.admin, icon: "shield-check" },
      { label: "Predictions", value: d.counts.predictions, icon: "target" },
    ])}<div class="grid" style="margin-top:24px"><article class="card span-6"><h3>Career score trend</h3>${chart(
      "analyticsTrend",
      "line",
      d.predictions.map((x) => x.date),
      d.predictions.map((x) => x.career_score),
      "Career score",
    )}</article><article class="card span-6"><h3>Placement probability</h3>${chart(
      "analyticsBar",
      "bar",
      d.predictions.map((x) => "#" + x.student_id),
      d.predictions.map((x) => x.placement_probability),
      "Placement %",
    )}</article></div>`,
  );
}
async function reportPage() {
  let d = await api("/placement-report"),
    r = d.records;
  shell(
    "placement-report",
    "Placement report",
    `${cards([
      { label: "Students", value: r.length, icon: "users" },
      {
        label: "Avg career score",
        value: pct(
          r.reduce((a, x) => a + (x.career_score || 0), 0) / (r.length || 1),
        ),
        icon: "award",
      },
      {
        label: "Avg placement",
        value:
          pct(
            r.reduce((a, x) => a + (x.placement_probability || 0), 0) /
              (r.length || 1),
          ) + "%",
        icon: "target",
      },
    ])}<article class="card" style="margin-top:24px"><h3>Placement records</h3>${table(
      r,
      [
        ["name", "Student"],
        ["email", "Email"],
        ["career_score", "Career score"],
        ["placement_probability", "Placement %"],
        ["status", "Status"],
        ["recommended_role", "Role"],
        ["date", "Date"],
      ],
    )}</article>`,
  );
}
async function mockAnalytics() {
  let d = await api("/mock-analytics"),
    r = d.records;
  shell(
    "mock-analytics",
    "Mock interview analytics",
    `${cards([
      { label: "Total interviews", value: r.length, icon: "messages-square" },
      {
        label: "Average score",
        value: pct(r.reduce((a, x) => a + (x.score || 0), 0) / (r.length || 1)),
        icon: "chart-line",
      },
    ])}<div class="grid" style="margin-top:24px"><article class="card span-6"><h3>Interview scores</h3>${chart(
      "mockBar",
      "bar",
      r.map((x) => x.student),
      r.map((x) => x.score),
      "Score",
    )}</article><article class="card span-6"><h3>Interview records</h3>${table(
      r,
      [
        ["student", "Student"],
        ["track", "Track"],
        ["score", "Score"],
        ["date", "Date"],
      ],
    )}</article></div>`,
  );
}
async function admin() {
  let d = await api("/admin/dashboard");
  shell(
    "admin",
    "Admin dashboard",
    `${cards([
      { label: "Students", value: d.counts.students, icon: "users" },
      { label: "Faculty", value: d.counts.faculty, icon: "graduation-cap" },
      { label: "Admins", value: d.counts.admin, icon: "shield-check" },
      { label: "Predictions", value: d.counts.predictions, icon: "target" },
    ])}<article class="card" style="margin-top:24px"><div class="table-tools"><h3>User management</h3><button class="btn btn-primary" id="addUser">${icon("user-plus")} Add user</button></div><div id="users">${userTable(d.users)}</div></article>`,
  );
  $("#addUser").onclick = () => userModal();
  $$("[data-edit]").forEach(
    (x) =>
      (x.onclick = () =>
        userModal(JSON.parse(decodeURIComponent(x.dataset.edit)))),
  );
  $$("[data-delete]").forEach(
    (x) =>
      (x.onclick = async () => {
        if (confirm("Delete this user?")) {
          await api("/admin/users/" + x.dataset.delete, { method: "DELETE" });
          toast("User deleted.");
          admin();
        }
      }),
  );
}
function userTable(users) {
  return `<div class="table-wrap"><table><thead><tr><th>Name</th><th>Email</th><th>Role</th><th></th></tr></thead><tbody>${users.map((u) => `<tr><td>${esc(u.name)}</td><td>${esc(u.email)}</td><td><span class="pill">${esc(u.role)}</span></td><td><button class="btn btn-ghost" data-edit="${encodeURIComponent(JSON.stringify(u))}">${icon("pencil")}</button><button class="btn btn-ghost" data-delete="${u.id}">${icon("trash-2")}</button></td></tr>`).join("")}</tbody></table></div>`;
}
function userModal(u) {
  let edit = !!u;
  document.body.insertAdjacentHTML(
    "beforeend",
    `<div class="modal-backdrop" id="modal"><form class="card modal" id="userForm"><h2>${edit ? "Edit" : "Add"} user</h2><div class="field" style="margin-top:18px"><label>Name</label><input id="uName" value="${esc(u?.name || "")}" required></div><div class="field" style="margin-top:14px"><label>Email</label><input id="uEmail" type="email" value="${esc(u?.email || "")}" required></div>${!edit ? `<div class="field" style="margin-top:14px"><label>Password</label><input id="uPassword" type="password" required></div>` : ""}<div class="field" style="margin-top:14px"><label>Role</label><select id="uRole">${["student", "faculty", "admin"].map((r) => `<option ${u?.role === r ? "selected" : ""}>${r}</option>`).join("")}</select></div><div class="actions" style="justify-content:flex-end;margin-top:22px"><button type="button" class="btn btn-secondary" id="cancel">Cancel</button><button class="btn btn-primary">Save user</button></div></form></div>`,
  );
  $("#cancel").onclick = () => $("#modal").remove();
  $("#userForm").onsubmit = async (e) => {
    e.preventDefault();
    try {
      let x = {
        name: $("#uName").value,
        email: $("#uEmail").value,
        role: $("#uRole").value,
      };
      if (!edit) x.password = $("#uPassword").value;
      await api(edit ? "/admin/users/" + u.id : "/admin/users", {
        method: edit ? "PUT" : "POST",
        body: JSON.stringify(x),
      });
      $("#modal").remove();
      toast("User saved.");
      admin();
    } catch (e) {
      toast(e.message, "error");
    }
  };
  render();
}
function toggleTheme() {
  let t = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
  document.documentElement.dataset.theme = t;
  localStorage.theme = t;
}
async function logout() {
  await api("/auth/logout", { method: "POST" });
  user = null;
  location.hash = "#/login";
}
const routes = {
  about,
  services,
  dashboard,
  placement: placementForm,
  "skill-gap": skillGap,
  career,
  "mock-interview": mockInterview,
  resume,
  chatbot,
  roadmap,
  leaderboard,
  aptitude,
  "aptitude-history": aptitudeHistory,
  eligibility,
  certificate,
  faculty,
  analytics,
  "placement-report": reportPage,
  "mock-analytics": mockAnalytics,
  "chat-history": chatHistory,
  admin,
};
async function router() {
  showRouteLoader();
  try {
    let page = location.hash.replace("#/", "") || "";
    if (page === "about") {
      about();
      return;
    }
    if (page === "services") {
      services();
      return;
    }
    if (!user) {
      try {
        user = (await api("/auth/me")).user;
      } catch {}
    }
    if (!user) {
      return page === "register"
        ? authPage("register")
        : page === "login"
          ? authPage("login")
          : landing();
    }
    if (!page || page === "login" || page === "register")
      page =
        user.role === "student"
          ? "dashboard"
          : user.role === "faculty"
            ? "faculty"
            : "admin";
    try {
      if (!routes[page]) throw Error("Page not found");
      await routes[page]();
    } catch (e) {
      shell(
        page,
        "Unable to load",
        `<article class="card empty"><h3>Something needs attention</h3><p>${esc(e.message)}</p></article>`,
      );
      toast(e.message, "error");
    }
  } finally {
    hideRouteLoader();
  }
}
document.documentElement.dataset.theme = localStorage.theme || "dark";
window.addEventListener("hashchange", router);
// Deferred so this first call happens after the rest of the script (below)
// has finished running — some helpers used deep in page functions are
// upgraded further down the file, and a synchronous first call here would
// run before that upgrade lands on a direct "#/about" or "#/services" load.
setTimeout(router, 0);

function titleCase(value) {
  const lowerCaseWords = new Set([
    "a",
    "an",
    "and",
    "of",
    "to",
    "the",
    "in",
    "for",
  ]);
  const acronyms = new Map([
    ["ai", "AI"],
    ["api", "API"],
    ["campusai", "CampusAI"],
    ["cgpa", "CGPA"],
    ["id", "ID"],
    ["pdf", "PDF"],
    ["sql", "SQL"],
    ["ui", "UI"],
    ["ux", "UX"],
  ]);

  return String(value)
    .split(" ")
    .map((word, index) => {
      const normalized = word.toLowerCase();

      if (acronyms.has(normalized)) {
        return acronyms.get(normalized);
      }

      if (index > 0 && lowerCaseWords.has(normalized)) {
        return normalized;
      }

      return normalized.charAt(0).toUpperCase() + normalized.slice(1);
    })
    .join(" ");
}

shell = function shell(page, title, content) {
  charts.forEach((chartInstance) => chartInstance.destroy());
  charts = [];

  const groups = nav[user.role] || [];
  const displayTitle = titleCase(title);

  app.innerHTML = `
    <div class="shell">
      <aside class="sidebar" id="sidebar">
        <a href="#/dashboard" class="brand">
          ${icon("graduation-cap")}
          CampusAI
        </a>
        <nav aria-label="Primary navigation">
          ${groups
            .map(
              ([group, entries]) => `
            <div class="nav-label">${titleCase(group)}</div>
                        ${entries
              .map(
                (entry) => `
              <a
                class="nav-item ${page === entry[0] ? "active" : ""}"
                href="#/${entry[0]}"
              >
                ${icon(entry[2])}
                <span>${titleCase(entry[1])}</span>
              </a>
            `,
              )
              .join("")}
          `,
            )
            .join("")}
        </nav>
        <div class="side-footer">
          <div class="user-chip">
            <span class="avatar">${esc(user.name[0])}</span>
            <span>
              <strong>${esc(user.name)}</strong><br>
              <small>${titleCase(user.role)}</small>
            </span>
          </div>
          <div class="actions" style="justify-content:space-between;margin-top:10px">
            <button class="btn btn-ghost" id="theme" aria-label="Toggle theme">
              ${icon("moon")}
            </button>
            <button class="btn btn-ghost" id="logout" aria-label="Sign out">
              ${icon("log-out")}
            </button>
          </div>
        </div>
      </aside>
      <main class="main">
        <header class="topbar">
          <div>
            <button class="btn btn-ghost mobile-menu" id="menu" aria-label="Open navigation">
              ${icon("menu")}
            </button>
            <h1 style="font-size:1.8rem">${displayTitle}</h1>
            <p>
              <a href="#/${user.role === "student" ? "dashboard" : user.role === "faculty" ? "faculty" : "admin"}">CampusAI</a>
              /
              ${displayTitle}
            </p>
          </div>
        </header>
        <section class="content">${content}</section>
      </main>
    </div>
  `;

  $("#logout").onclick = async (event) => {
    const button = event.currentTarget;
    button.classList.add("is-loading");
    button.disabled = true;

    try {
      await logout();
    } catch (error) {
      toast(error.message, "error");
      button.classList.remove("is-loading");
      button.disabled = false;
    }
  };
  $("#theme").onclick = toggleTheme;

  const menu = $("#menu");

  if (menu) {
    menu.onclick = () => $("#sidebar").classList.toggle("open");
  }

  render();
};

authPage = function authPage(type) {
  const isRegister = type === "register";
  let selectedRole = "student";

  const roleControl = `
    <div class="field" style="margin-top:14px">
      <label>I Am Signing In As</label>
      <div class="role-control" role="tablist" aria-label="Account role">
        <button class="role-option active" data-role="student" type="button" role="tab">
          ${icon("graduation-cap")} Student
        </button>
        <button class="role-option" data-role="faculty" type="button" role="tab">
          ${icon("briefcase")} Faculty
        </button>
        <button class="role-option" data-role="admin" type="button" role="tab">
          ${icon("shield")} Admin
        </button>
      </div>
    </div>
  `;

  const year = new Date().getFullYear();

  app.innerHTML = `
    <div class="landing auth-landing">
      ${publicNav("")}
      <section class="auth-section">
        <form class="card auth-card" id="authForm">
          <span class="eyebrow">${isRegister ? "Get Started" : "Welcome Back"}</span>
          <h1 style="font-size:2rem;margin-top:8px">
            ${isRegister ? "Create Your Account" : "Sign In to CampusAI"}
          </h1>
          <p class="muted">
            ${isRegister ? "Your personalized placement journey starts here." : "Pick up right where your career work left off."}
          </p>
          ${
            isRegister
              ? `
            <div class="field">
              <label for="name">Full Name</label>
              <input id="name" required>
            </div>
          `
              : ""
          }
          ${roleControl}
          <div class="field" style="margin-top:14px">
            <label for="email">Email</label>
            <input id="email" type="email" required>
          </div>
          <div class="field" style="margin-top:14px">
            <label for="password">Password</label>
            <div class="password-row" style="position:relative">
              <input id="password" type="password" required style="padding-right:44px">
              <button type="button" class="btn btn-ghost" id="togglePassword" aria-label="Show password" style="position:absolute;right:4px;top:50%;transform:translateY(-50%);padding:6px">
                ${icon("eye")}
              </button>
            </div>
          </div>
          <button class="btn btn-primary btn-lg" id="authSubmit" style="width:100%;margin-top:22px">
            ${isRegister ? "Create Account" : "Sign In"}
            ${icon("arrow-right")}
          </button>
          <p class="muted" style="text-align:center">
            ${
              isRegister
                ? 'Already registered? <a href="#/login" style="color:var(--color-primary)">Sign In</a>'
                : 'New to CampusAI? <a href="#/register" style="color:var(--color-primary)">Create an Account</a>'
            }
          </p>
        </form>
        <p class="auth-footnote">© ${year} CampusAI — built for your placement journey.</p>
      </section>
      ${publicFooter()}
    </div>
  `;

  wirePublicNav();

  $$("[data-role]").forEach((button) => {
    button.onclick = () => {
      selectedRole = button.dataset.role;
      $$("[data-role]").forEach((option) =>
        option.classList.toggle("active", option === button),
      );
    };
  });

  $("#togglePassword").onclick = () => {
    const passwordInput = $("#password");
    const toggleButton = $("#togglePassword");
    const isHidden = passwordInput.type === "password";

    passwordInput.type = isHidden ? "text" : "password";
    toggleButton.innerHTML = icon(isHidden ? "eye-off" : "eye");
    toggleButton.setAttribute(
      "aria-label",
      isHidden ? "Hide password" : "Show password",
    );
    render();
  };

  $("#authForm").onsubmit = async (event) => {
    event.preventDefault();

    const submitButton = $("#authSubmit");
    submitButton.classList.add("is-loading");
    submitButton.disabled = true;

    try {
      if (isRegister) {
        await api("/auth/register", {
          method: "POST",
          body: JSON.stringify({
            name: $("#name").value,
            email: $("#email").value,
            password: $("#password").value,
            role: selectedRole,
          }),
        });

        toast("Registration Successful. Sign In to Continue.");
        location.hash = "#/login";
        return;
      }

      const response = await api("/auth/login", {
        method: "POST",
        body: JSON.stringify({
          email: $("#email").value,
          password: $("#password").value,
        }),
      });

      if (response.user.role !== selectedRole) {
        await api("/auth/logout", { method: "POST" });
        throw Error(
          `This account is registered as ${titleCase(response.user.role)}. Please select the correct role and try again.`,
        );
      }

      user = response.user;
      location.hash = `#/${user.role === "student" ? "dashboard" : user.role === "faculty" ? "faculty" : "admin"}`;
    } catch (error) {
      toast(error.message, "error");
    } finally {
      submitButton.classList.remove("is-loading");
      submitButton.disabled = false;
    }
  };

  render();
};

chart = function chart(id, type, labels, data, label = "Score") {
  setTimeout(() => {
    const canvas = $(`#${id}`);

    if (!canvas) {
      return;
    }

    const styles = getComputedStyle(document.documentElement);
    const primary = styles.getPropertyValue("--color-primary").trim();
    const accent = styles.getPropertyValue("--color-accent").trim();

    charts.push(
      new Chart(canvas, {
        type,
        data: {
          labels,
          datasets: [
            {
              label,
              data,
              borderColor: primary,
              backgroundColor:
                type === "line"
                  ? `${primary}25`
                  : [primary, accent, "#B45309", "#1D4ED8"],
              fill: type === "line",
              tension: 0.35,
            },
          ],
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: {
              display: false,
            },
          },
        },
      }),
    );
  }, 0);

  return `<div class="chart-box"><canvas id="${id}"></canvas></div>`;
};

router = async function router() {
  const page = location.hash.replace("#/", "") || "";

  if (page === "about") {
    about();
    return;
  }
  if (page === "services") {
    services();
    return;
  }

  app.innerHTML = `
    <main class="main" style="margin-left:0;width:100%">
      <div class="grid">
        <div class="skeleton span-3"></div>
        <div class="skeleton span-3"></div>
        <div class="skeleton span-3"></div>
        <div class="skeleton span-3"></div>
        <div class="skeleton span-12"></div>
      </div>
    </main>
  `;

  if (!user) {
    try {
      user = (await api("/auth/me")).user;
    } catch {
      user = null;
    }
  }

  if (!user) {
    if (page === "register") {
      authPage("register");
      return;
    }

    if (page === "login") {
      authPage("login");
      return;
    }

    landing();
    return;
  }

  const resolvedPage =
    !page || page === "login" || page === "register"
      ? user.role === "student"
        ? "dashboard"
        : user.role === "faculty"
          ? "faculty"
          : "admin"
      : page;

  try {
    if (!routes[resolvedPage]) {
      throw Error("Page not found");
    }

    await routes[resolvedPage]();
  } catch (error) {
    shell(
      resolvedPage,
      "Unable to Load",
      `
      <article class="card empty">
        <h3>Something Needs Attention</h3>
        <p>${esc(error.message)}</p>
      </article>
    `,
    );
    toast(error.message, "error");
  }
};

document.addEventListener(
  "submit",
  (event) => {
    const form = event.target;
    const confirmationMessages = {
      answerForm: "Submit your interview answers for scoring?",
      aptForm:
        "Submit your aptitude test? Your current answers will be finalized.",
    };
    const message = confirmationMessages[form.id];

    if (!message || form.dataset.confirmed === "true") {
      return;
    }

    event.preventDefault();
    event.stopImmediatePropagation();

    if (window.confirm(message)) {
      form.dataset.confirmed = "true";
      form.requestSubmit();
    }
  },
  true,
);

function animateMetrics() {
  $$(".metric-value").forEach((element) => {
    if (element.dataset.animated === "true") {
      return;
    }

    const source = element.textContent.trim();
    const match = source.match(/^(-?\d+(?:\.\d+)?)(.*)$/);

    if (!match) {
      return;
    }

    element.dataset.animated = "true";
    const target = Number(match[1]);
    const suffix = match[2];
    const startedAt = performance.now();
    const duration = 800;

    const tick = (now) => {
      const progress = Math.min((now - startedAt) / duration, 1);
      const eased = 1 - (1 - progress) ** 3;
      const value = target * eased;
      const display = Number.isInteger(target)
        ? Math.round(value)
        : value.toFixed(1);

      element.textContent = `${display}${suffix}`;

      if (progress < 1) {
        requestAnimationFrame(tick);
      }
    };

    requestAnimationFrame(tick);
  });

  $$(".progress").forEach((element) => {
    requestAnimationFrame(() => element.classList.add("is-animated"));
  });
}

render = function render() {
  lucide.createIcons();

  const labelSelectors = [
    "h1",
    "h2",
    "h3",
    "button",
    ".nav-label",
    ".metric-label",
    ".field > label",
    "th",
  ];

  $$(labelSelectors.join(",")).forEach((element) => {
    const textNodes = [...element.childNodes].filter(
      (node) => node.nodeType === Node.TEXT_NODE,
    );

    textNodes.forEach((node) => {
      const text = node.textContent.trim();

      if (text) {
        node.textContent = ` ${titleCase(text)} `;
      }
    });
  });

  animateMetrics();
  initReveals();
  initTilt();
  $("#appLoading")?.classList.add("is-hidden");
};

toast = function toast(message, type = "ok") {
  const toastElement = document.createElement("div");
  toastElement.className = `toast ${type === "error" ? "error" : "ok"}`;
  toastElement.textContent = message;
  $("#toasts").append(toastElement);

  window.setTimeout(() => {
    toastElement.style.opacity = "0";
    toastElement.style.transform = "translateX(18px)";
    window.setTimeout(() => toastElement.remove(), 180);
  }, 4000);
};

async function motionApi(path, options = {}) {
  const activeElement = document.activeElement;
  const button =
    activeElement instanceof HTMLButtonElement
      ? activeElement
      : activeElement?.closest?.("button");
  const shouldIndicateLoading =
    button && options.method && options.method !== "GET";
  const originalLabel = shouldIndicateLoading ? button.innerHTML : "";

  if (shouldIndicateLoading) {
    button.disabled = true;
    button.classList.add("is-loading");
    button.innerHTML = "Processing…";
  }

  try {
    const isFormData = options.body instanceof FormData;
    const headers = isFormData
      ? options.headers || {}
      : { "Content-Type": "application/json", ...(options.headers || {}) };
    const response = await fetch(`/api${path}`, { ...options, headers });
    const isJson = (response.headers.get("content-type") || "").includes(
      "json",
    );
    const payload = isJson ? await response.json() : response;

    if (!response.ok) {
      throw Error(payload.error || "Something went wrong.");
    }

    return payload;
  } finally {
    if (shouldIndicateLoading && button.isConnected) {
      button.disabled = false;
      button.classList.remove("is-loading");
      button.innerHTML = originalLabel;
      render();
    }
  }
}

function showConversation(studentName, messages) {
  const transcript = messages
    .map(
      (message) => `
    <div class="message me">${esc(message.question)}</div>
    <div class="message bot">
      <div>${esc(message.answer)}</div>
      <div class="conversation-meta">${esc(message.date)}</div>
    </div>
  `,
    )
    .join("");

  document.body.insertAdjacentHTML(
    "beforeend",
    `
    <div class="modal-backdrop" id="conversationModal">
      <section class="card modal conversation-modal" role="dialog" aria-modal="true">
        <div class="table-tools">
          <div>
            <span class="eyebrow">Student Conversation</span>
            <h2>${esc(studentName)}</h2>
          </div>
          <button class="btn btn-ghost" id="closeConversation" aria-label="Close conversation">
            ${icon("x")}
          </button>
        </div>
        <div class="messages">${transcript}</div>
      </section>
    </div>
  `,
  );

  const modal = $("#conversationModal");
  const close = () => modal.remove();

  $("#closeConversation").onclick = close;
  modal.onclick = (event) => {
    if (event.target === modal) {
      close();
    }
  };

  render();
}

async function chatHistory() {
  const response = await api("/chat-history");
  const conversations = Object.groupBy(
    response.history,
    ({ student }) => student,
  );
  const rows = Object.entries(conversations)
    .map(
      ([student, messages]) => `
    <tr class="conversation-row" data-student="${encodeURIComponent(student)}">
      <td>${esc(student)}</td>
      <td>${esc(messages.at(-1).question)}</td>
      <td>${esc(messages.at(-1).date)}</td>
      <td><span class="pill">${messages.length} Messages</span></td>
    </tr>
  `,
    )
    .join("");

  shell(
    "chat-history",
    "Chat History",
    `
    <article class="card">
      <div class="table-tools">
        <div>
          <h3>Student Conversations</h3>
          <p class="muted">Select a student to view their complete conversation.</p>
        </div>
      </div>
      ${
        rows
          ? `
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Student</th>
                <th>Latest Question</th>
                <th>Last Activity</th>
                <th>Messages</th>
              </tr>
            </thead>
            <tbody>${rows}</tbody>
          </table>
        </div>
      `
          : `
        <div class="empty">
          <h3>No Conversations Yet</h3>
          <p>Student chatbot conversations will appear here.</p>
        </div>
      `
      }
    </article>
  `,
  );

  $$(".conversation-row").forEach((row) => {
    row.onclick = () => {
      const student = decodeURIComponent(row.dataset.student);
      showConversation(student, conversations[student]);
    };
    row.tabIndex = 0;
    row.onkeydown = (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        row.click();
      }
    };
  });
}

routes["chat-history"] = chatHistory;