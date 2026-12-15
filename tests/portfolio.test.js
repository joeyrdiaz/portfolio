// Run: node tests/portfolio.test.js
const fs = require("fs");
const path = require("path");
const assert = require("assert");

const root = path.join(__dirname, "..");
const html = fs.readFileSync(path.join(root, "index.html"), "utf8");
const resume = fs.readFileSync(path.join(root, "resume.html"), "utf8");

let pass = 0;
const t = (name, fn) => {
  fn();
  pass += 1;
  console.log("ok", pass, name);
};

t("index positions as Data Scientist", () => {
  assert.ok(html.includes("Data Scientist"));
  assert.ok(!html.toLowerCase().includes("jobber"));
});

t("index features three proof repos", () => {
  for (const repo of ["credit-risk-threshold", "austin-str-rents", "housing-credit-rag"]) {
    assert.ok(html.includes(repo), repo);
    assert.ok(html.includes(`https://github.com/joeyrdiaz/${repo}`), repo + " link");
  }
});

t("index has contact and resume link", () => {
  assert.ok(html.includes("joeyrdiaz@gmail.com"));
  assert.ok(html.includes('href="resume.html"'));
});

t("resume is DS framed with Kairos on top", () => {
  assert.ok(resume.includes("Data Scientist"));
  assert.ok(resume.includes("Kairos Living"));
  const kairos = resume.indexOf("Kairos Living");
  const meridian = resume.indexOf("MeridianLink");
  assert.ok(kairos > -1 && meridian > kairos);
});

t("resume includes the three projects", () => {
  for (const repo of ["credit-risk-threshold", "austin-str-rents", "housing-credit-rag"]) {
    assert.ok(resume.includes(repo), repo);
  }
});

console.log("\n" + pass + " portfolio checks passed");
