# Roadmap: магистратура → Lead/Principal AI Systems Engineer

Период: сентябрь 2026 — август 2027  
Исходная позиция: Senior AI Software Engineer, 10+ лет в production-разработке; React Native, TypeScript/JavaScript, React, C#, T-SQL, mobile/web/backend.  
Цель: не начинать новую профессию с нуля, а превратить существующий senior-бэкграунд в профиль **AI Engineer → AI Platform/Systems Engineer → Lead/Principal/Architect**, способный самостоятельно доводить AI-продукт от API и данных до evals, deployment, observability и security.

## Решение по магистратуре

Выбирать **«Софтуерни технологии за системи с изкуствен интелект» (1 год)**. Диплом Пловдивского университета по специальности «Софтуерно инженерство» относится к профессиональному направлению **4.6 «Информатика и компютърни науки»**, поэтому он соответствует опубликованному условию приема на одногодичную программу.

Почему не «Софтуерно инженерство и технологии»: соседняя программа практичнее в контейнерах, backend, базах, security и data engineering, но большая часть ее курсов дублирует уже имеющийся опыт. Обновленный план AI-программы 2026/27 убрал из специализирующего года generic backend-блок и сконцентрировал обязательные дисциплины на современном состоянии AI, теоретических основах, BDI- и реактивных агентах, онтологиях, интеллектуальных и мультиагентных архитектурах. Для текущего профиля это более полезное дополнение, чем еще один год общей software engineering.

В официальном профиле 2026/27 прямо упомянута интеграция с большими и малыми языковыми моделями, однако названия обязательных дисциплин не гарантируют практику по LLM API, RAG, evals, observability, cloud, MLOps и LLM security. Пока подробные syllabi этого не подтвердят, эти области считаются внешним обязательным треком.

Оптимальная формула:

> **Магистратура = теория, академический статус и обязательный выбор дипломной работы вместо госэкзамена.**  
> **Собственный проект = коммерчески применимый production-стек и доказательство уровня Lead/Principal.**

## Как использовать учебный план 2026/27

Одногодичная программа содержит **68 ECTS**: 30 в первом семестре и 38 во втором. Опубликованы 400 аудиторных и 2 040 общих часов. Два электива дают 10 ECTS, практикум — 3 ECTS, дипломная работа или государственный экзамен — 15 ECTS. Для этого roadmap выбирается только дипломная работа.

| Семестр | Дисциплина | ECTS | Артефакт в общем capstone |
|---|---|---:|---|
| I | Насоки и състояние на съвременния изкуствен интелект | 4 | Model/architecture selection memo и карта рисков |
| I | Теоретични основи на системи с изкуствен интелект | 6 | Формальная постановка задачи, baselines и дизайн оценки |
| I | Интелигентни BDI агенти | 5 | Явная модель beliefs/goals/policies и state machine |
| I | Онтологично инженерство | 5 | Доменная онтология, knowledge graph/metadata и grounding |
| I | Интелигентни софтуерни архитектури | 5 | C4/sequence diagrams и архитектурные ADR |
| I | Избираема дисциплина №1 | 5 | Закрыть LLM/ML-пробел, а не повторять web/backend |
| II | Разработване на реактивни агенти | 5 | Event-driven обработчики и реакции без LLM в control loop |
| II | Реактивни агентни архитектури | 5 | Queue, retries, idempotency, compensation и backpressure |
| II | Технологии и средства за многоагентни приложения | 5 | Handoff contracts и сравнение single-agent/multi-agent |
| II | Избираема дисциплина №2 | 5 | Neural networks, AI security или более глубокий LLM-курс |
| II | Практикум по практически проект | 3 | Работающий end-to-end vertical slice capstone |
| II | Дипломная работа | 15 | Воспроизводимый эксперимент, текст, demo и защита |

### Элективы 2025/2026 и преподаватели

Проверено **4 октября 2026 г.** В опубликованных решениях факультетского совета за 2025/2026 перечислены шесть элективов для магистров направлений **4.5 «Математика» и 4.6 «Информатика и компютърни науки»**; AI-программа относится к 4.6. Зимний список утверждён [19.11.2025, решение №5](https://fmi.uni-plovdiv.bg/index.jsp?id=5090&ln=1), летний — [22.04.2026, решение №2](https://fmi.uni-plovdiv.bg/index.jsp?id=5203&ln=1).

| Семестр 2025/2026 | Дисциплина — официальное болгарское название | Преподаватели, указанные в колонке «Лектори» |
|---|---|---|
| I, зимний — электив №1 | Архитектура и управление на системи за обработка на големи данни | доц. д-р Владимир Вълканов; д-р Михаил Петров |
| I, зимний — электив №1 | Визуално програмиране на генеративни модели с ComfyUI | проф. д-р Антон Илиев; инф. Виктор Матански |
| I, зимний — электив №1 | Информационна сигурност | доц. д-р Николай Касъклиев |
| II, летний — электив №2 | Обработка на данни чрез големи езикови модели и машинно учене | доц. д-р Владимир Вълканов; д-р Михаил Петров |
| II, летний — электив №2 | Меки умения за IT специалисти, част 1 | проф. д-р Николай Павлов; хон. ас. Габриела Николова |
| II, летний — электив №2 | Теория на генеративното изкуство | проф. д-р Антон Илиев; ас. Виктор Матански |

Имена и должности приведены по таблицам соответствующего семестра. «Хон. ас.» — приглашённый ассистент, «инф.» — информатик. Распределение лекций и упражнений между преподавателями в этих решениях не указано. Это утверждённый перечень прошлого года, а не подтверждение проведения каждого курса для конкретной группы.

### Выбор элективов 2026/2027

На **4 октября 2026 г.** публично подтверждённый список для этой магистерской группы не найден; в учебном плане остаются два слота по 5 ECTS. Прошлогодние курсы и состав преподавателей не считаются автоматически доступными в 2026/2027. Свежие [объявления об элективах для редовно обучение](https://fmi.uni-plovdiv.bg/news.jsp?ln=1&newsId=2911&newsPageNumber=1) относятся к бакалаврским специальностям и не подтверждают доступность для магистратуры.

Стратегия выбора после подтверждения текущего списка и syllabi:

1. Приоритет №1 — прошлогодний магистерский курс по обработке данных с LLM и ML либо более глубокий GenAI/LLM-курс, если он будет предложен в 2026/2027.
2. Приоритет №2 — neural networks/математический курс или AI/security; прошлогодняя магистерская информационная безопасность — один из возможных вариантов при подтверждении содержания и запуска.
3. Курсы из общего каталога, включая «Основи на големите езикови модели» и «Интегриране на ИИ в софтуерни приложения», рассматривать только после подтверждения доступа магистрам. Для прикладного AI-курса проверить, идёт ли syllabus дальше уже знакомых API и web-разработки и включает ли RAG, evals, safety и observability.

## Что известно о поступлении и цене

- Подача документов во ФМИ: **10 сентября — 2 октября 2026**, в рабочие дни, Новое здание ПУ, бул. „България“ №236, кабинеты 337, 339 и 340.
- Классиране: **7 октября 2026**.
- Запись: **7–16 октября 2026**.
- Для подачи: заявление, диплом/уверение, документ об оплате кандидатской таксы; по общим правилам также нужно предъявить документ личности.
- Кандидатская такса: **€25**.
- Прием на платное обучение — по документам; средний балл диплома должен быть не ниже «Добър».
- Обучение оплачивается двумя равными взносами в начале семестров.
- Точное расписание 2026/27 пока не опубликовано. В 2025/26 занятия шли концентрированными очными блоками преимущественно по субботам и воскресеньям, но это только ориентир, а не гарантия нового расписания.

Точная такса магистратуры на 2026/27 на 27 августа 2026 еще не опубликована. Последняя официальная ставка 2025/26 для нового студента этого направления — **€1 947,23 / 3 808,46 лв за первый год**, то есть расчетно **€973,62 / 1 904,23 лв за семестр**. Ранее названные 1 795 лв за семестр относились к тарифу старшего курса и для нового одногодичного магистра были занижены.

Рабочий бюджет на год:

| Статья | Резерв |
|---|---:|
| Обучение | €2 000–2 150 |
| Кандидатская и мелкие административные расходы | €50–100 |
| LLM API для разработки и evals | €250–450 |
| Cloud, БД, observability, домен | €200–400 |
| Аварийный запас | €300 |
| **Итого** | **€2 800–3 400** |

Двухгодичный вариант не нужен: он предназначен для бакалавров из других профессиональных направлений и добавляет базовые дисциплины, которые уже покрыты дипломом и опытом.

До подачи документов позвонить по **032/261-736, 032/261-755 или 032/261-788** и получить шесть ответов:

1. Какова утвержденная такса 2026/27 и первый семестровый платеж?
2. Когда опубликуют расписание и сохранятся ли выходные интенсивы?
3. Набрана ли минимальная группа и подтвержден ли запуск программы?
4. Можно ли получить detailed syllabi восьми обязательных AI-дисциплин и список используемых технологий?
5. Какие два электива гарантированно доступны этой программе и в каких семестрах?
6. Кто может руководить современной LLM/RAG/agent thesis и можно ли заранее согласовать тему и общий capstone?

## Один проект вместо двенадцати учебных поделок

На протяжении года развивается один capstone: **AI Workflow Platform / Operations Copilot**.

Это multi-tenant платформа с:

- Python/FastAPI backend;
- typed LLM gateway через Responses API;
- PostgreSQL + pgvector и hybrid RAG;
- агентными workflow с явным состоянием, retries и idempotency;
- MCP tools/resources;
- human approval перед side effects;
- eval-набором и regression gate в CI;
- OpenTelemetry traces, cost/latency/quality metrics;
- Docker, GitHub Actions, Azure Container Apps и Terraform;
- тонким React Native-клиентом, использующим уже сильную сторону разработчика.

Проект должен одновременно стать практикумом магистратуры, основой дипломной работы, GitHub case study и демонстрацией для работодателя/клиента.

Предлагаемая тема диплома:

> **«Проектирование и оценка ontology-grounded агентной системы с LLM, RAG, MCP-инструментами и контролем человека»**.

Она напрямую связывает университетские онтологии, BDI/реактивных агентов и мультиагентные приложения с современными LLM, evals и production-архитектурой.

Главный исследовательский вопрос:

> Улучшает ли ontology grounding в сочетании с явным BDI/state-machine workflow качество, безопасность и воспроизводимость агентной системы по сравнению с обычным RAG и свободным LLM-agent loop?

Минимальный эксперимент диплома сравнивает: direct LLM → hybrid RAG → RAG + ontology grounding → явный workflow → оправданный multi-agent вариант. Метрики: task success, retrieval recall, groundedness/citation correctness, unsafe-action rate, latency и стоимость. Multi-agent включается в финальную архитектуру только при измеренном выигрыше.

## Режим работы

68 ECTS за один год — тяжелая программа, даже если фактическое расписание снова будет блочным. Опубликованные 2 040 часов — номинальная ECTS-нагрузка, а не реалистичный дополнительный бюджет для человека с full-time работой; поэтому успех зависит от устранения дублирования.

- Неделя без университетского интенсива: **10–12 часов** — 4 часа разработки, 2 часа теории/статей, 2 часа лаборатории и evals, 2 часа интеграции/текста; оставшиеся 0–2 часа — резерв.
- Неделя с полным учебным уикендом: **4–6 часов вне занятий** только на закрепление и сохранение рабочего состояния проекта.
- Май–июль, практикум и thesis: при необходимости **12–16 часов**, временно уменьшая публичный контент и необязательный UI.
- Любая курсовая работа должна становиться модулем, экспериментом, ADR или главой capstone; отдельные учебные поделки не делать.
- Соотношение усилий: **50% код и эксплуатация, 20% теория, 15% evals/research, 10% документация/thesis, 5% публичное доказательство**.
- Каждый месяц заканчивается работающим increment, измерением и коротким engineering note/ADR.

## Помесячный план

| Месяц | Фокус и связь с магистратурой | Что сделать | Definition of Done |
|---|---|---|---|
| **Сентябрь 2026** | Поступление и снятие неопределенности по новому плану. | Подать документы; получить syllabi, список элективов, расписание и shortlist руководителей. Освоить только отличия production Python. Создать FastAPI skeleton, PostgreSQL и CI. | Есть письменный decision pack по программе; выбран приоритет элективов; 2 потенциальных руководителя; репозиторий собирается одной командой, тесты проходят в CI. |
| **Октябрь** | «Состояние современного AI» и теоретические основы. | Сформулировать thesis question и baselines. Реализовать typed LLM gateway: Responses API, streaming, Structured Outputs, tools, timeout/retry, usage/cost. Framework пока не использовать. | Thesis one-pager; 50 golden cases; ≥98% schema-valid outputs; для каждого вызова есть model, latency, tokens, cost и trace ID. |
| **Ноябрь** | Теоретические основы + электив №1; data/retrieval baseline. | Добавить ingestion, metadata, embeddings, PostgreSQL/pgvector, full-text + vector hybrid search и citations. | ≥100 размеченных вопросов; измерены recall@5, answer correctness и groundedness; hybrid retrieval улучшает выбранную baseline-метрику ≥15%. |
| **Декабрь** | BDI, онтологическая инженерия и интеллектуальные архитектуры. | Описать доменную онтологию, связать ее с metadata, permissions и tool schemas. Реализовать workflow plan → retrieve → act → verify. | Онтология версионируется; есть C4 и state diagram; 30 сценарных тестов; retry не повторяет side effect; сравнение RAG и ontology-grounded RAG воспроизводимо. |
| **Январь 2027** | Завершение I семестра и экзамены. | Собрать `v0.1`; сравнить direct LLM, RAG, ontology grounding и BDI/state-machine. Согласовать дипломную концепцию с руководителем. | Воспроизводимый eval report; ≥80% успешных сценариев; demo 5 минут; thesis proposal и список литературы приняты руководителем. |
| **Февраль** | Буфер между семестрами; production foundation. | Multi-tenancy, auth/RBAC, audit log, background jobs, SSE/WebSocket, quotas и тонкий React Native-клиент. Спроектировать event model второго семестра. | Cross-tenant leakage = 0; write API идемпотентны; UI показывает streaming/citations; event contracts описаны до реализации реактивных агентов. |
| **Март** | Разработка реактивных агентов и реактивные архитектуры. | Добавить очередь/события, MCP server/client, три инструмента и approval для write-actions. Отделить детерминированные реакции от LLM reasoning. | 3 MCP tools с JSON Schema; allowlist, timeout/retry/compensation; любой внешний write требует подтверждения; contract tests проходят в CI. |
| **Апрель** | Многоагентные приложения. | Реализовать только оправданные роли и handoff contracts. Добавить OpenTelemetry и agent evals; сравнить single-agent и multi-agent на одном наборе. | ≥100 normal/adversarial cases; multi-agent остается только при измеримом выигрыше; CI блокирует значимую регрессию; trace включает retrieval/model/tool spans. |
| **Май** | Электив №2 и практикум по проекту. | Представить vertical slice как университетский практикум. Добавить Docker Compose, GitHub Actions, Azure Container Apps, managed PostgreSQL, managed identity и Terraform. | Университет принимает общий capstone вместо отдельной поделки; запуск ≤15 минут; deploy/rollback проверены; секретов в repo и образах нет. |
| **Июнь** | Завершение II семестра; фиксация thesis protocol. | Caching, model routing, budgets, circuit breaker и load tests. Threat model: prompt injection, exfiltration, excessive agency, unbounded consumption. Заморозить dataset, metrics и experiment plan. | Стоимость representative workload снижена ≥30% без падения eval-score; SLO/runbook; 100 security cases; руководитель утвердил dataset, baselines, metrics и ablations. |
| **Июль** | Основной эксперимент и текст диплома. | Прогнать все baselines/ablations, провести error analysis, зафиксировать архитектуру и ограничения. Подготовить thesis draft, benchmark, diagrams и demo. | `v1.0`; результаты воспроизводимы из clean checkout; eval/cost/security reports; дипломная работа готова на 80–90%. |
| **Август** | Завершение thesis и рыночная упаковка. | Закрыть замечания руководителя. Сделать 2 case studies, CV/LinkedIn и system-design narrative под Lead/Principal AI Systems Engineer. | Готовый draft к формальной подаче; 2 case studies; 3 публикации; 5 mock design reviews; 10 целевых разговоров и конкретное предложение с ROI-метрикой. |

Подробный календарь первого месяца: [Сентябрь 2026 — самостоятельное обучение по дням](september-2026-daily-plan.md).

## Учебные материалы — только необходимые

### 0. Теоретическая база для первого курса

- [AIMA — мой анализ и маршрут чтения для курса 17–18 октября](research/aima-course-analysis-2026-10-18.md). Книга Russell и Norvig привязана к «Насоки и състояние на съвременния изкуствен интелект» по уточнению студента; [расписание 2026/27](https://fmi.uni-plovdiv.bg/index.jsp?id=5060&ln=1) подтверждает курс, даты и преподавателя, но не содержит списка обязательной литературы.

### 1. Python и backend

- [The Python Tutorial](https://docs.python.org/3/tutorial/) — пройти выборочно: data structures, modules, errors, classes, typing/async; не тратить время на вводное программирование.
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/) — dependencies, async, security, testing, background tasks, deployment.

### 2. LLM application engineering

- [Responses API](https://developers.openai.com/api/docs/guides/migrate-to-responses), [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs) и [Function calling](https://developers.openai.com/api/docs/guides/function-calling) в официальной документации OpenAI.
- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course/chapter1/1) — только главы 1–2 в первой половине года; fine-tuning не начинать, пока evals не докажут необходимость.

### 3. RAG, agents и MCP

- [OpenAI Retrieval guide](https://developers.openai.com/api/docs/guides/retrieval) и [pgvector](https://github.com/pgvector/pgvector).
- [OpenAI Agents SDK](https://developers.openai.com/api/docs/guides/agents) — после собственного tool loop.
- [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/get-started/).

### 4. Evals, observability и security

- [Working with evals](https://developers.openai.com/api/docs/guides/evals) и [Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals).
- [OpenTelemetry for Python](https://opentelemetry.io/docs/languages/python/).
- [OWASP Top 10 for LLM and GenAI](https://genai.owasp.org/initiatives/top-10-for-llm-and-genai/).

### 5. Deployment и platform engineering

- [Docker Get Started](https://docs.docker.com/get-started/) и [GitHub Actions Quickstart](https://docs.github.com/en/actions/get-started/quickstart).
- [Azure Container Apps + PostgreSQL](https://learn.microsoft.com/en-us/azure/developer/python/tutorial-deploy-python-web-app-azure-container-apps-01) и [Azure AI Architecture Center](https://learn.microsoft.com/en-us/azure/architecture/ai-ml/idea/ai-at-the-edge).
- [Terraform on Azure](https://developer.hashicorp.com/terraform/tutorials/azure-get-started).

Azure — рекомендуемый default из-за уже имеющегося C#/.NET и enterprise-бэкграунда. Если текущая компания использует AWS/GCP, заменить только deployment-модуль; остальная архитектура не меняется.

## Что сознательно не включать в первый год

- Не изучать одновременно LangChain, LangGraph, CrewAI, AutoGen и несколько agent SDK. Последовательность: **raw API → один Agents SDK → MCP**.
- Не превращать roadmap в отдельную DevOps-профессию. Docker, CI/CD, Terraform, cloud и observability изучаются ровно настолько, чтобы надежно эксплуатировать AI-систему.
- Не уходить в отдельный cybersecurity-трек. Нужны threat modeling, identity, tenant isolation, prompt-injection defenses, least privilege и auditability.
- Не начинать Kubernetes, если его не требует текущая работа. Сначала managed containers; Kubernetes — следующий шаг после работающей платформы.
- Не тратить месяцы на сертификаты. Сертификат имеет смысл только под конкретную вакансию/повышение и после capstone.
- Не делать fine-tuning «для галочки». Сначала prompt/context/tool design, retrieval и evals; fine-tuning — только при измеренном устойчивом разрыве качества.

## Контрольные точки

- **30 сентября:** подтверждены syllabus, элективы, расписание, запуск группы и shortlist руководителей.
- **31 октября:** thesis one-pager, production-grade Python service и измеряемый LLM gateway.
- **31 января:** `v0.1` с RAG, ontology grounding, BDI/state workflow и принятым thesis proposal.
- **30 апреля:** reactive/MCP/multi-agent comparison, approvals, evals и observability.
- **30 июня:** cloud deploy, CI/CD, IaC, SLO, threat model и утвержденный experiment protocol.
- **31 августа:** thesis draft, capstone и рыночное доказательство уровня AI Systems/Platform Engineer.

Если контрольная точка не выполнена, не добавлять новый framework. Урезать scope, довести работающий вертикальный slice и только затем двигаться дальше.

## Официальные источники по университету

- [Магистерские программы и сроки приема 2026/27](https://uni-plovdiv.bg/pages/index/1311/)
- [Официальные правила приема 2026/27](https://uni-plovdiv.bg/uploads/site/Mag26-27/pravila_2026.pdf)
- [Описание программ ФМИ 2026/27](https://uni-plovdiv.bg/uploads/site/Mag26-27/06_FMI_2026.pdf)
- [Учебный план AI-программы](https://fmi-plovdiv.org/index.jsp?id=5245&ln=1)
- [Элективы магистратуры 2025/26 и преподаватели: зимний семестр, решение №5](https://fmi.uni-plovdiv.bg/index.jsp?id=5090&ln=1)
- [Элективы магистратуры 2025/26 и преподаватели: летний семестр, решения №2–3](https://fmi.uni-plovdiv.bg/index.jsp?id=5203&ln=1)
- [Элективы зимнего семестра 2026/27: объявление для бакалаврских специальностей](https://fmi.uni-plovdiv.bg/news.jsp?ln=1&newsId=2911&newsPageNumber=1)
- [Учебный план «Софтуерно инженерство»: профессиональное направление 4.6](https://fmi.uni-plovdiv.bg/index.jsp?id=2572&ln=1)
- [Учебный план «Софтуерно инженерство и технологии»](https://www.fmi-plovdiv.org/index.jsp?id=5008)
- [Страница актуальных такс](https://uni-plovdiv.bg/pages/index/62/)
- [Подробная оценка программы и benchmark gaps](research/fmi-plovdiv-ai-masters-evaluation.md)
