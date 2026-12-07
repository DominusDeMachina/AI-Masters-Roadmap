(() => {
  const prodA = document.getElementById("prod-a");
  const prodB = document.getElementById("prod-b");
  const result = document.getElementById("sim-result");

  function updateSimulator() {
    const a = Number(prodA.value);
    const b = Number(prodB.value);
    const first = 2 * a + b;
    const second = a + b;
    document.getElementById("prod-a-value").textContent = String(a);
    document.getElementById("prod-b-value").textContent = String(b);
    document.getElementById("resource-one").textContent = first + " из 5";
    document.getElementById("resource-two").textContent = second + " из 3";
    const firstFill = document.getElementById("resource-one-fill");
    const secondFill = document.getElementById("resource-two-fill");
    firstFill.style.width = Math.min(100, first / 5 * 100) + "%";
    secondFill.style.width = Math.min(100, second / 3 * 100) + "%";
    firstFill.classList.toggle("over", first > 5);
    secondFill.classList.toggle("over", second > 3);
    if (first === 5 && second === 3) {
      result.textContent = "Точное решение: оба запаса использованы полностью.";
    } else if (first > 5 || second > 3) {
      result.textContent = "План невозможен: хотя бы один ресурс закончится раньше.";
    } else {
      result.textContent = "План возможен, но часть ресурсов останется. Найди точное решение.";
    }
  }
  prodA.addEventListener("input", updateSimulator);
  prodB.addEventListener("input", updateSimulator);
  updateSimulator();

  const quizForm = document.getElementById("quiz-form");
  const preview = document.getElementById("answers-preview");
  function answerString() {
    const picks = [];
    let answered = 0;
    for (let n = 1; n <= 12; n++) {
      const selected = quizForm.querySelector('input[name="q' + n + '"]:checked');
      if (selected) answered++;
      picks.push(String(n) + (selected ? selected.value : "—"));
    }
    document.getElementById("quiz-count").textContent = answered + " из 12 отвечено";
    document.getElementById("quiz-progress-fill").style.width = answered / 12 * 100 + "%";
    preview.textContent = answered ? picks.join(" ") : "Выбери варианты — здесь появится строка для чата.";
    return picks.join(" ");
  }
  quizForm.addEventListener("change", answerString);
  answerString();

  document.getElementById("copy-answers").addEventListener("click", async () => {
    const value = answerString();
    const button = document.getElementById("copy-answers");
    try {
      if (!navigator.clipboard) throw new Error("Clipboard API unavailable");
      await navigator.clipboard.writeText(value);
    } catch {
      const area = document.createElement("textarea");
      area.value = value;
      area.style.position = "fixed";
      area.style.opacity = "0";
      document.body.appendChild(area);
      area.select();
      const copied = document.execCommand("copy");
      area.remove();
      if (!copied) {
        preview.textContent = value + " — выдели и скопируй эту строку.";
        return;
      }
    }
    button.textContent = "Ответы скопированы";
    setTimeout(() => { button.textContent = "Скопировать мои ответы"; }, 1800);
  });

  const readingProgress = document.getElementById("reading-progress");
  function updateReadingProgress() {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    readingProgress.style.width = (max > 0 ? window.scrollY / max * 100 : 0) + "%";
  }
  window.addEventListener("scroll", updateReadingProgress, { passive: true });
  window.addEventListener("resize", updateReadingProgress);
  updateReadingProgress();

  const tocLinks = [...document.querySelectorAll(".toc-list a")];
  const sectionMap = new Map(tocLinks.map(link => [link.getAttribute("href").slice(1), link]));
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      tocLinks.forEach(link => link.classList.remove("active"));
      const link = sectionMap.get(entry.target.id);
      if (link) link.classList.add("active");
    }
  }, { rootMargin: "-15% 0px -70% 0px", threshold: 0 });
  document.querySelectorAll(".lesson, .quiz").forEach(section => observer.observe(section));

  document.querySelectorAll(".mobile-toc nav a").forEach(link => {
    link.addEventListener("click", () => { document.querySelector(".mobile-toc").open = false; });
  });
})();
