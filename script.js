/* ===================== Traducciones ===================== */
const english = {
  skip: "Skip to content",
  navJourney: "Experience",
  navProjects: "Projects",
  navSkills: "Skills",
  navContact: "Contact",
  navCv: "CV",
  heroStatus: "Open to opportunities · Trujillo, Peru",
  heroRole: "Systems & security · IT support · Development",
  heroLead: "I manage Active Directory and Ubuntu servers, implemented Wazuh, and automated security alerts to Slack. I also develop in Java, C# and .NET, and PHP with Laravel.",
  ctaCv: "Download CV (Spanish)",
  ctaContact: "Contact me",
  fact1: "Current role",
  fact2: "Security & servers",
  fact3n: "6 roles",
  fact3: "In IT and security since 2020",
  journeyEyebrow: "Experience",
  journeyTitle: "Where I've worked",
  nowChip: "Current",
  gerenciaDate: "Oct 2026 — Present",
  gerenciaRole: "Records Assistant · systems and support duties",
  g1: "I manage Active Directory: accounts and group policies. I found excessive permissions and reorganized them into groups based on each person's role.",
  g2: "I implemented Wazuh for security monitoring and automated Active Directory alerts to Slack, replacing manual log reviews.",
  g5: "After an attack through remote desktop, server access moved to VPN only, and I set up alerts for data encryption.",
  g3: "I program in Java on Apache Tomcat and manage the Ubuntu server where the application runs.",
  g4: "I'm implementing biometric attendance and automated WhatsApp notifications, and I provide user support.",
  soltecDate: "Mar — Sep 2026",
  soltecRole: "Programmer and support analyst",
  soltecText: "Desktop apps in C# and .NET 8 (Windows Forms, WebView2) and web systems with PHP and Laravel on SQL Server. User support, automation with Python and Playwright, and electronic invoicing testing, with task tracking in Jira.",
  rolexDate: "Nov 2023 — Jan 2025",
  rolexRole: "Software developer and technology support",
  rolexText: "I implemented solutions and provided technology support; I developed a mobile app with geolocation for attendance tracking.",
  arqkonDate: "Jul — Oct 2023",
  arqkonRole: "BIM designer",
  arqkonText: "I designed plans for Bicentennial schools following international BIM standards.",
  untDate: "Jun 2022 — Feb 2023",
  untRole: "Pre-professional web development internship",
  untText: "I developed the institutional website, recognized as a contribution to SINEACE accreditation.",
  tisDate: "Feb 2020 — Feb 2021",
  tisRole: "Fraud monitoring technician",
  tisText: "In the Prevention Department, I verified requests and sales, identified errors and signs of fraud, and reported findings to protect customers and the company.",
  eduTitle: "Education",
  edu1: "IT Platforms and Services Architecture (technical degree)",
  edu1s: "Graduate · 2022 – 2024",
  edu2: "Software Engineering",
  edu2s: "5 semesters completed · started in 2017",
  projectsEyebrow: "Projects",
  projectsTitle: "What I've built",
  statusLive: "In use",
  adTitle: "Security monitoring: Wazuh and Active Directory",
  adText: "I implemented Wazuh and an automation that detects directory changes and suspicious sign-ins and posts them to Slack right away. It replaced manual log reviews with alerts that are handled immediately.",
  mockNote: "Illustrative view",
  slack1: "Repeated failed sign-ins on an account",
  slack2: "A group membership was changed",
  slack3: "New user account created",
  statusBuilding: "In development",
  joseKind: "Support center",
  joseText: "Requests and tickets with full traceability, chat, and real-time updates.",
  nissiKind: "Own product",
  nissiText: "Management of services, appointments, and availability. Users, roles, and payments are part of the planned scope.",
  pipelineTitle: "DevSecOps pipeline",
  pipelineType: "CI/CD security with GitHub Actions, Gitleaks, Bandit, and Trivy.",
  owaspTitle: "OWASP Top 10 lab",
  owaspType: "Vulnerability analysis and technical reporting.",
  eduType: "Content about scam prevention and digital safety.",
  facultyTitle: "School of Nursing website",
  facultyType: "Institutional web development at UNT.",
  skillsEyebrow: "Skills",
  skillsTitle: "What I work with",
  sk1: "Security & servers",
  sk2: "Development",
  sk3: "Databases",
  sk4: "QA & DevOps",
  contactTitle: "Let's talk?",
  contactText: "I want to grow in cybersecurity, server administration, and IT support, while keeping up with development."
};

const textNodes = [...document.querySelectorAll("[data-i18n]")];
const spanishText = new Map(textNodes.map((el) => [el, el.textContent]));
const languageToggle = document.getElementById("languageToggle");
let locale = "es";

function applyLanguage(next) {
  locale = next;
  const en = next === "en";
  textNodes.forEach((el) => { el.textContent = en && english[el.dataset.i18n] ? english[el.dataset.i18n] : spanishText.get(el); });
  document.documentElement.lang = next;
  document.title = en ? "Leidy Diana Principe Quispe · Cinapri | Portfolio" : "Leidy Diana Principe Quispe · Cinapri";
  document.querySelector(".nav-links").setAttribute("aria-label", en ? "Main navigation" : "Navegación principal");
  document.querySelector(".hero-photo img").alt = en ? "Portrait of Leidy Diana Principe Quispe" : "Retrato de Leidy Diana Principe Quispe";
  languageToggle.textContent = en ? "ES" : "EN";
  languageToggle.setAttribute("aria-label", en ? "Cambiar al español" : "Switch to English");
  try { localStorage.setItem("cv-locale", next); } catch (_) {}
}

try { if (localStorage.getItem("cv-locale") === "en") locale = "en"; } catch (_) {}
languageToggle.hidden = false;
if (locale === "en") applyLanguage("en");
languageToggle.addEventListener("click", () => applyLanguage(locale === "es" ? "en" : "es"));
document.getElementById("year").textContent = String(new Date().getFullYear());

/* ===================== Logos de tecnologías ===================== */
// [nombre, archivo en assets/tech, iniciales cuando no hay logotipo]
const TECH = {
  wazuh: ["Wazuh", null, "WZ"], ad: ["Active Directory", null, "AD"], windows: ["Windows Server", "windows.svg"],
  ubuntu: ["Ubuntu Server", "ubuntu.svg"], tomcat: ["Apache Tomcat", "tomcat.svg"], slack: ["Slack", "slack.svg"],
  java: ["Java", "java.svg"], csharp: ["C#", "csharp.svg"], dotnet: [".NET 8", "dotnet.svg"],
  php: ["PHP", "php.svg"], laravel: ["Laravel", "laravel.svg"], javascript: ["JavaScript", "javascript.svg"],
  tailwind: ["Tailwind CSS", "tailwind.svg"], vite: ["Vite", "vite.svg"], reverb: ["Laravel Reverb", "reverb.svg"],
  sqlserver: ["SQL Server", "microsoftsqlserver.svg"], mariadb: ["MariaDB", "mariadb.svg"], mysql: ["MySQL", "mysql.svg"],
  sqlite: ["SQLite", "sqlite.svg"], python: ["Python", "python.svg"], playwright: ["Playwright", "playwright.svg"],
  phpunit: ["PHPUnit", "phpunit.svg"], docker: ["Docker", "docker.svg"], githubactions: ["GitHub Actions", "githubactions.svg"],
  git: ["Git", "git.svg"], jira: ["Jira", null, "JI"]
};
const icon = (key, alt) => {
  const [name, file, glyph] = TECH[key];
  return file
    ? `<img src="assets/tech/${file}" alt="${alt ? name : ""}" width="22" height="22" loading="lazy">`
    : `<b class="glyph"${alt ? ` role="img" aria-label="${name}"` : ""}>${glyph}</b>`;
};
document.querySelectorAll(".logo-row").forEach((row) => {
  row.innerHTML = row.dataset.logos.split(",").map((k) => `<li title="${TECH[k][0]}">${icon(k, true)}</li>`).join("");
});
document.querySelectorAll(".chips").forEach((list) => {
  list.innerHTML = list.dataset.logos.split(",").map((k) => `<li><span class="logo">${icon(k, false)}</span>${TECH[k][0]}</li>`).join("");
});

/* ===================== Sección activa en el menú ===================== */
const navLinks = [...document.querySelectorAll(".nav-links a")];
if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      navLinks.forEach((a) => a.classList.toggle("is-active", a.getAttribute("href") === `#${entry.target.id}`));
    });
  }, { rootMargin: "-45% 0px -50% 0px" });
  navLinks.forEach((a) => io.observe(document.querySelector(a.getAttribute("href"))));
}
