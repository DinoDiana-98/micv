document.documentElement.classList.add("js");

/* ===================== Traducciones ===================== */
const english = {
  skip: "Skip to content",
  navAbout: "About",
  navJourney: "Journey",
  navProjects: "Projects",
  navContact: "Contact",
  navCv: "CV",
  heroStatus: "Open to opportunities · Trujillo, Peru",
  heroHello: "Hi, I'm",
  heroRolePrefix: "I work in",
  motto1: "I listen to understand.",
  motto2: "I build to solve.",
  ctaJourney: "See my journey",
  ctaCv: "Download CV (Spanish)",
  floatA: "Customers & operations",
  floatB: "Technology & quality",
  aboutEyebrow: "About me",
  aboutTitle: "One thread runs through my career: <em>solving problems.</em>",
  statementLabel: "From customer to code",
  statementText: "I started in telephone sales and customer service. I later worked in operations, fraud monitoring, and support, bringing that perspective into software development, quality, server administration, and security.",
  pathPeople: "People",
  pathProcess: "Processes",
  pathTech: "Technology",
  stat1: "professional roles",
  stat2: "own products in development",
  stat3: "technologies and tools",
  stat4: "start of my career",
  strength1Title: "Listening and communication",
  strength1Text: "I answered questions and promoted mobile plans by phone, explaining options and helping customers understand them.",
  strength2Title: "Thoughtful follow-up",
  strength2Text: "I verified sales and requests, reported signs of fraud, and escalated incidents to protect the customer experience.",
  strength3Title: "Technical understanding",
  strength3Text: "I combine support, development, and security to understand both people and the systems they use.",
  qaLabel: "QA & automation",
  qaTitle: "Testing is building too.",
  qa1: "Electronic invoicing testing at SOLTECJS",
  qa2: "Automation with Python and Playwright",
  qa3: "Work with SQL Server and MariaDB",
  qa4: "PHPUnit and GitHub Actions in my projects",
  focusLabel: "Where I want to contribute",
  focusText: "Prospecting and following up on technology services, combining listening, organization, and technical judgment.",
  tag1: "Prospecting",
  tag2: "Support",
  tag3: "QA",
  tag4: "Web development",
  tag5: "Customer service",
  journeyEyebrow: "Journey",
  journeyTitle: "From conversation <em>to product.</em>",
  teleatentoDate: "Dec 2016 — Sep 2017",
  teleatentoRole: "Sales and back-office advisor",
  teleatentoText: "In Telesales Argentina, I promoted mobile plans by phone and handled questions using +Simple, Remedy, and Equifax. I later supported Movistar landline operations in the back office.",
  tgestionaDate: "Sep 2019 — Feb 2020",
  tgestionaRole: "Data entry specialist",
  tgestionaText: "I used mobile and landline service applications such as Atis, CMS, and Gestel, and escalated widespread incidents.",
  tisDate: "Feb 2020 — Feb 2021",
  tisRole: "Fraud monitoring technician",
  tisText: "In the Prevention Department, I verified requests and sales, identified errors and signs of fraud, and reported findings to protect customers and the company.",
  untDate: "Jun 2022 — Feb 2023",
  untRole: "Pre-professional web development internship",
  untText: "I developed the institutional website, recognized as a contribution to SINEACE accreditation.",
  arqkonDate: "Jul — Oct 2023",
  arqkonRole: "BIM designer",
  arqkonText: "I designed plans for Bicentennial schools following international BIM standards.",
  rolexDate: "Nov 2023 — Jan 2025",
  rolexRole: "Software developer and technology support",
  rolexText: "I implemented solutions and provided technology support; I developed a mobile app with geolocation for attendance tracking.",
  soltecDate: "Mar — Sep 2026",
  soltecRole: "Programmer and support analyst",
  soltecText: "Desktop apps in C# and .NET 8 (Windows Forms, WebView2) and web systems with PHP and Laravel on SQL Server. User support, automation with Python and Playwright, and electronic invoicing testing.",
  gerenciaDate: "Oct 2026 — Present",
  gerenciaRole: "Records Assistant · systems and support duties",
  gerenciaText: "I manage Active Directory (accounts, policies, and access) and the Ubuntu server with Tomcat that runs the Java app I program. I implemented Wazuh and Slack alerts, plus biometric attendance and WhatsApp notifications.",
  nowChip: "Current",
  nowLabel: "Right now · Gerencia SAC",
  nowTitle: "I manage Active Directory and monitor security with Wazuh.",
  nowText: "I implemented Wazuh and automated Slack alerts: directory changes and suspicious sign-ins show up instantly. Before, logs were reviewed by hand.",
  feed4: "Security event logged in Wazuh",
  feed1: "Suspicious sign-in detected",
  feed2: "Directory group changed",
  feed3: "Alert sent to Slack",
  statusLive: "In use",
  adKind: "Automation · Gerencia SAC",
  adTitle: "Security monitoring: Wazuh and Active Directory",
  adText: "I implemented Wazuh and an automation that detects directory changes and suspicious sign-ins and posts them to Slack right away. It replaced manual event log reviews with alerts that can be acted on immediately.",
  adFocus: "Security · access · real-time alerts",
  slack1: "Repeated failed sign-ins on an account",
  slack2: "A group membership was changed",
  slack3: "New user account created",
  javaTitle: "Java application on Apache Tomcat and Ubuntu",
  javaType: "Java development and administration of the Ubuntu server: restarts and Tomcat service startup at Gerencia SAC.",
  bioTitle: "Biometric attendance system",
  bioType: "Clock-ins, validations, and reports for the HR team at Gerencia SAC.",
  waTitle: "Automated WhatsApp notifications",
  waType: "An automated process I own end to end at Gerencia SAC.",
  nextTitle: "The next chapter?",
  nextText: "It could be written with your team.",
  nextCta: "Let's talk",
  projectsEyebrow: "Own projects",
  projectsTitle: "Products that <em>keep growing.</em>",
  projectsIntro: "Automations already running at work and my own products still in development. I show the real status of each one.",
  statusBuilding: "In development",
  joseKind: "Customer support center system",
  joseText: "I'm building José to organize requests and tickets with full traceability. I'm also adding chat and real-time updates.",
  focusWord: "Focus",
  joseFocus: "Support · tickets · follow-up",
  nissiKind: "Own management product",
  nissiText: "I'm developing NISSI around services, appointments, and availability. Users, roles, processes, and payments are part of the planned scope.",
  scopeWord: "Planned scope",
  nissiFocus: "Services · appointments · users · payments",
  mockT1: "Service question",
  mockT2: "Request follow-up",
  mockT3: "Escalated incident",
  mockOpen: "Open",
  mockProg: "In progress",
  mockDone: "Solved",
  mockMsg1: "Hi, I need help with my request.",
  mockMsg2: "Sure! I'm already looking into it.",
  mockNote: "Illustrative view",
  d1: "Mon", d2: "Tue", d3: "Wed", d4: "Thu", d5: "Fri",
  mockS1: "Service",
  mockS2: "Appointment",
  mockS3: "Available",
  moreWorkTitle: "Other work and practice",
  pipelineTitle: "DevSecOps pipeline",
  pipelineType: "CI/CD security practice with GitHub Actions, Gitleaks, Bandit, and Trivy.",
  viewRepository: "View repository",
  facultyTitle: "School of Nursing website",
  facultyType: "Institutional web development during my internship at UNT.",
  viewSite: "View website",
  attendanceTitle: "Mobile attendance app",
  attendanceType: "Geolocation-based solution developed at Rolex Constructores SAC.",
  appliedWork: "Applied experience",
  owaspTitle: "OWASP Top 10 lab",
  owaspType: "Vulnerability analysis and technical reporting practice.",
  practice: "Practice",
  eduType: "Educational content about scam prevention and digital safety.",
  viewChannel: "View channel",
  contactEyebrow: "Contact",
  contactTitle: "Let's talk?",
  contactText: "I want to grow in cybersecurity, server administration, and IT support, while keeping up with development. If my profile fits your team, I'd be glad to have a conversation."
};

const roles = {
  es: ["ciberseguridad", "seguridad con Wazuh", "servidores Ubuntu", "desarrollo web", "soporte técnico", "Active Directory", "Java y Tomcat", "C# y .NET", "QA y automatización", "atención al cliente", "prevención de fraude"],
  en: ["cybersecurity", "security with Wazuh", "Ubuntu servers", "web development", "technical support", "Active Directory", "Java & Tomcat", "C# & .NET", "QA & automation", "customer service", "fraud prevention"]
};

const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const textNodes = [...document.querySelectorAll("[data-i18n]")];
const htmlNodes = [...document.querySelectorAll("[data-i18n-html]")];
const spanishText = new Map(textNodes.map((el) => [el, el.textContent]));
const spanishHtml = new Map(htmlNodes.map((el) => [el, el.innerHTML]));
const languageToggle = document.getElementById("languageToggle");
let locale = "es";

function applyLanguage(next) {
  locale = next;
  const en = next === "en";
  textNodes.forEach((el) => { el.textContent = en && english[el.dataset.i18n] ? english[el.dataset.i18n] : spanishText.get(el); });
  htmlNodes.forEach((el) => { el.innerHTML = en && english[el.dataset.i18nHtml] ? english[el.dataset.i18nHtml] : spanishHtml.get(el); });
  document.documentElement.lang = next;
  document.title = en ? "Leidy Diana Principe Quispe · Cinapri | Portfolio" : "Leidy Diana Principe Quispe · Cinapri";
  document.querySelector(".nav-links").setAttribute("aria-label", en ? "Main navigation" : "Navegación principal");
  document.querySelector(".hero-photo img").alt = en ? "Portrait of Leidy Diana Principe Quispe" : "Retrato de Leidy Diana Principe Quispe";
  document.getElementById("badgeText").textContent = en ? "DEVELOPMENT · SUPPORT · QA · SERVICE · " : "DESARROLLO · SOPORTE · QA · ATENCIÓN · ";
  document.getElementById("roleWord").textContent = roles[next][roleIndex % roles[next].length];
  languageToggle.textContent = en ? "ES" : "EN";
  languageToggle.setAttribute("aria-label", en ? "Cambiar al español" : "Switch to English");
  try { localStorage.setItem("cv-locale", next); } catch (_) {}
}

/* ===================== Rol que rota ===================== */
let roleIndex = 0;
const roleWord = document.getElementById("roleWord");
if (!reducedMotion) {
  setInterval(() => {
    roleWord.classList.remove("in");
    roleWord.classList.add("out");
    setTimeout(() => {
      roleIndex += 1;
      roleWord.textContent = roles[locale][roleIndex % roles[locale].length];
      roleWord.classList.remove("out");
      roleWord.classList.add("in");
    }, 340);
  }, 2400);
}

try { if (localStorage.getItem("cv-locale") === "en") locale = "en"; } catch (_) {}
languageToggle.hidden = false;
applyLanguage(locale);
languageToggle.addEventListener("click", () => applyLanguage(locale === "es" ? "en" : "es"));
document.getElementById("year").textContent = String(new Date().getFullYear());

/* ===================== Nombre letra por letra ===================== */
let charIndex = 0;
document.querySelectorAll("[data-split]").forEach((line) => {
  const words = line.textContent.split(" ");
  line.textContent = "";
  words.forEach((word, w) => {
    const wordSpan = document.createElement("span");
    wordSpan.style.whiteSpace = "nowrap";
    [...word].forEach((letter) => {
      const span = document.createElement("span");
      span.className = "char";
      span.textContent = letter;
      span.style.setProperty("--i", charIndex++);
      span.setAttribute("aria-hidden", "true");
      wordSpan.appendChild(span);
    });
    line.appendChild(wordSpan);
    if (w < words.length - 1) line.appendChild(document.createTextNode(" "));
  });
});
requestAnimationFrame(() => setTimeout(() => document.querySelector(".hero-title").classList.add("is-in"), 120));

/* ===================== Cinta de tecnologías ===================== */
const TECH = {
  php: ["PHP", "php.svg"], laravel: ["Laravel", "laravel.svg"], javascript: ["JavaScript", "javascript.svg"],
  vite: ["Vite", "vite.svg"], tailwind: ["Tailwind CSS", "tailwind.svg"], css: ["CSS", "css.svg"],
  axios: ["Axios", "axios.svg"], echo: ["Laravel Echo", "echo.svg"], reverb: ["Laravel Reverb", "reverb.svg"],
  pusher: ["Pusher.js", "pusher.svg"], mariadb: ["MariaDB", "mariadb.svg"], mysql: ["MySQL", "mysql.svg"],
  sqlite: ["SQLite", "sqlite.svg"], sqlserver: ["SQL Server", "microsoftsqlserver.svg"], python: ["Python", "python.svg"],
  playwright: ["Playwright", "playwright.svg"], phpunit: ["PHPUnit", "phpunit.svg"], docker: ["Docker", "docker.svg"],
  compose: ["Docker Compose", "compose.png"], githubactions: ["GitHub Actions", "githubactions.svg"], git: ["Git", "git.svg"],
  composer: ["Composer", "composer.svg"], npm: ["npm", "npm.svg"], chromium: ["Chromium", "chromium.png"], blade: ["Blade", null, "B"],
  csharp: ["C#", "csharp.svg"], dotnet: [".NET 8", "dotnet.svg"], slack: ["Slack", "slack.svg"], windows: ["Windows Server", "windows.svg"],
  ad: ["Active Directory", null, "AD"], wazuh: ["Wazuh", null, "WZ"],
  java: ["Java", "java.svg"], tomcat: ["Apache Tomcat", "tomcat.svg"], ubuntu: ["Ubuntu Server", "ubuntu.svg"], winforms: ["Windows Forms", null, "WF"], webview2: ["WebView2", null, "WV"]
};
function techChip(key) {
  const [name, file, glyph] = TECH[key];
  const li = document.createElement("li");
  li.className = "tech-chip";
  li.innerHTML = `<span class="logo">${file ? `<img src="assets/tech/${file}" alt="" width="20" height="20" loading="lazy">` : `<b>${glyph}</b>`}</span><span></span>`;
  li.lastChild.textContent = name;
  return li;
}
function fillMarquee(id, keys) {
  const track = document.getElementById(id);
  keys.forEach((k) => track.appendChild(techChip(k)));
  const clone = track.cloneNode(true);
  clone.removeAttribute("id");
  clone.setAttribute("aria-hidden", "true");
  track.after(clone);
}
fillMarquee("marqueeA", ["java", "tomcat", "csharp", "dotnet", "winforms", "webview2", "php", "laravel", "blade", "javascript", "vite", "tailwind", "css", "axios", "echo", "reverb", "pusher", "git"]);
fillMarquee("marqueeB", ["wazuh", "ubuntu", "ad", "windows", "slack", "sqlserver", "mariadb", "mysql", "sqlite", "python", "playwright", "phpunit", "docker", "compose", "githubactions", "chromium", "composer", "npm"]);

document.querySelectorAll(".logo-row").forEach((row) => {
  row.dataset.logos.split(",").forEach((key) => {
    const [name, file, glyph] = TECH[key];
    const li = document.createElement("li");
    li.dataset.name = name;
    if (key === "phpunit") li.dataset.wide = "";
    li.innerHTML = file ? `<img src="assets/tech/${file}" alt="${name}" loading="lazy">` : `<b class="logo-glyph" role="img" aria-label="${name}">${glyph}</b>`;
    row.appendChild(li);
  });
});

/* ===================== Aparición al hacer scroll ===================== */
const revealEls = document.querySelectorAll("[data-reveal]");
if ("IntersectionObserver" in window && !reducedMotion) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("is-in");
      io.unobserve(entry.target);
    });
  }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
  revealEls.forEach((el) => {
    const siblings = [...el.parentElement.children].filter((c) => c.hasAttribute("data-reveal"));
    el.style.setProperty("--d", `${Math.min(siblings.indexOf(el), 6) * 70}ms`);
    io.observe(el);
  });
} else {
  revealEls.forEach((el) => el.classList.add("is-in"));
}

/* ===================== Contadores ===================== */
document.querySelectorAll("[data-count]").forEach((el) => {
  if (reducedMotion || !("IntersectionObserver" in window)) return;
  const target = Number(el.dataset.count);
  el.textContent = "0";
  const io = new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting) return;
    io.disconnect();
    const start = performance.now();
    const tick = (now) => {
      const p = Math.min((now - start) / 1300, 1);
      el.textContent = String(Math.round(target * (1 - Math.pow(1 - p, 4))));
      if (p < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }, { threshold: 0.6 });
  io.observe(el);
});

/* ===================== Trayectoria horizontal ===================== */
const journey = document.querySelector(".journey");
const pin = journey.querySelector(".journey-pin");
const track = journey.querySelector(".journey-track");
const bar = journey.querySelector(".journey-bar");
const wide = window.matchMedia("(min-width: 861px)");
let distance = 0;

function layoutJourney() {
  const horizontal = wide.matches && !reducedMotion;
  journey.classList.toggle("is-static", !horizontal);
  if (!horizontal) {
    pin.style.height = "";
    track.style.transform = "";
    return;
  }
  distance = Math.max(0, track.scrollWidth - window.innerWidth);
  pin.style.height = `${window.innerHeight + distance}px`;
  updateJourney();
}
function updateJourney() {
  if (journey.classList.contains("is-static")) return;
  const rect = pin.getBoundingClientRect();
  const total = pin.offsetHeight - window.innerHeight;
  const p = total > 0 ? Math.min(Math.max(-rect.top / total, 0), 1) : 0;
  track.style.transform = `translate3d(${-p * distance}px, 0, 0)`;
  bar.style.setProperty("--p", p.toFixed(4));
}
layoutJourney();
window.addEventListener("resize", layoutJourney);
wide.addEventListener("change", layoutJourney);
document.fonts && document.fonts.ready.then(layoutJourney);

/* ===================== Nav, scroll y sección activa ===================== */
const nav = document.getElementById("nav");
const navLinks = [...document.querySelectorAll(".nav-links a")];
let ticking = false;
function onScroll() {
  nav.classList.toggle("is-scrolled", window.scrollY > 24);
  updateJourney();
  const mid = window.innerHeight * 0.4;
  let current = null;
  navLinks.forEach((link) => {
    const section = document.querySelector(link.getAttribute("href"));
    const r = section.getBoundingClientRect();
    if (r.top <= mid && r.bottom > mid) current = link;
  });
  navLinks.forEach((link) => link.classList.toggle("is-active", link === current));
  ticking = false;
}
window.addEventListener("scroll", () => {
  if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
}, { passive: true });
onScroll();

/* ===================== Efectos de cursor ===================== */
const finePointer = window.matchMedia("(pointer: fine)").matches;
if (finePointer && !reducedMotion) {
  const glow = document.querySelector(".cursor-glow");
  window.addEventListener("pointermove", (e) => {
    glow.style.setProperty("--cx", `${e.clientX}px`);
    glow.style.setProperty("--cy", `${e.clientY}px`);
  }, { passive: true });

  document.querySelectorAll(".glow").forEach((card) => {
    card.addEventListener("pointermove", (e) => {
      const r = card.getBoundingClientRect();
      card.style.setProperty("--mx", `${e.clientX - r.left}px`);
      card.style.setProperty("--my", `${e.clientY - r.top}px`);
    });
  });

  document.querySelectorAll(".magnetic").forEach((btn) => {
    btn.addEventListener("pointermove", (e) => {
      const r = btn.getBoundingClientRect();
      const x = (e.clientX - r.left - r.width / 2) * 0.25;
      const y = (e.clientY - r.top - r.height / 2) * 0.35;
      btn.style.transform = `translate(${x}px, ${y}px)`;
    });
    btn.addEventListener("pointerleave", () => { btn.style.transform = ""; });
  });

  const photo = document.querySelector(".hero-photo");
  photo.addEventListener("pointermove", (e) => {
    const r = photo.getBoundingClientRect();
    const x = (e.clientX - r.left) / r.width - 0.5;
    const y = (e.clientY - r.top) / r.height - 0.5;
    photo.querySelector(".photo-frame").style.transform = `perspective(900px) rotateY(${x * 10}deg) rotateX(${-y * 10}deg)`;
  });
  photo.addEventListener("pointerleave", () => { photo.querySelector(".photo-frame").style.transform = ""; });
}
