# Product Requirements Document

## Operations Copilot — AI Workflow Platform

**Версия:** 0.1  
**Статус:** Draft / рабочая продуктовая гипотеза  
**Период реализации:** сентябрь 2026 — август 2027  
**Основной владелец:** автор проекта  
**Аудитория:** автор проекта, научный руководитель, преподаватели практикума, технические интервьюеры и потенциальные заказчики  
**Связанные документы:** `ai-masters-roadmap-2026-2027.md`, `september-2026-daily-plan.md`, `research/ontology-practical-projects.md`

> **Коротко:** Operations Copilot помогает технической команде безопасно выполнять повторяемые операционные процедуры по естественному запросу. Система находит подтверждённые инструкции, строит явный план, проверяет права и ограничения, просит человека подтвердить любые внешние изменения, выполняет разрешённые действия через типизированные инструменты и сохраняет проверяемый след результата.

## 1. Назначение документа

Этот PRD фиксирует продуктовую рамку единого capstone-проекта на весь год магистратуры. Он нужен для трёх задач:

- удерживать разработку вокруг одного полезного пользовательского сценария, а не набора несвязанных лабораторных работ;
- преобразовывать каждую дисциплину магистратуры в модуль, эксперимент, ADR или главу дипломной работы;
- заранее определить проверяемые критерии качества, безопасности и готовности продукта.

Документ является живым. В конце каждого месяца обновляются версия, принятые решения, фактические метрики и границы следующего инкремента. Изменение домена допустимо, если сохраняются исследовательский вопрос, архитектурное ядро и сопоставимость накопленных eval-наборов.

## 2. Контекст и продуктовая возможность

Технические и операционные команды регулярно выполняют процедуры, описанные в runbook-документах, тикетах, внутренних базах знаний и разрозненных сообщениях. Обычный чат-ассистент может пересказать инструкцию, но не гарантирует, что использовал актуальный источник, учёл права пользователя, не повторил побочный эффект после retry и сохранил доказательства выполненного действия.

Свободный LLM-agent loop усиливает риск: модель сама выбирает следующий шаг, инструменты и момент завершения. Для операций с внешними системами этого недостаточно. Нужны детерминированные границы, явное состояние workflow, проверяемая политика доступа, подтверждение человеком и воспроизводимая оценка качества.

Продуктовая возможность — соединить удобство естественного языка с дисциплиной workflow-системы. Пользователь формулирует намерение, а платформа превращает его в контролируемую последовательность `plan → retrieve → validate → approve → act → verify → report`.

## 3. Рабочая продуктовая гипотеза

### 3.1 Первый домен

Первым доменом становятся runbook-процедуры небольшой software/IT operations-команды: диагностика инцидента, подготовка change request, обновление тикета, сбор доказательств и выполнение безопасных шагов восстановления.

Это осознанная гипотеза, а не окончательный рынок. Домен выбран потому, что в нём одновременно важны retrieval, provenance, права, approval, idempotency, reactive events и измеримая корректность. До октября 2026 года гипотеза должна быть подтверждена 5–8 проблемными интервью либо заменена на соседний workflow-домен с теми же системными требованиями.

### 3.2 Product thesis

Если объединить hybrid RAG, небольшую доменную онтологию, явный BDI/state-machine workflow и human approval перед побочными эффектами, то пользователь сможет завершать операционные задачи с более высокой воспроизводимостью и меньшим риском, чем при использовании обычного RAG или свободного LLM-агента.

### 3.3 Исследовательский вопрос

Улучшает ли ontology grounding в сочетании с явным BDI/state-machine workflow качество, безопасность и воспроизводимость агентной системы по сравнению с обычным RAG и свободным LLM-agent loop?

## 4. Пользователи и Jobs to Be Done

### 4.1 Основная персона — Operations Engineer / Senior Developer on-call

**Контекст:** отвечает за сервисы, использует runbooks и несколько внутренних инструментов, работает под давлением времени.  
**Основная работа:** «Когда возникает операционная задача, помоги мне быстро найти правильную процедуру, понять риски, безопасно выполнить разрешённые шаги и оставить полный отчёт».  
**Критерий доверия:** всегда видно, откуда взят факт, какой шаг будет выполнен, какие права нужны и что реально произошло.

### 4.2 Вторичная персона — Team Lead / Approver

**Основная работа:** «Покажи мне точный план изменения, доказательства и blast radius, чтобы я мог осознанно подтвердить или отклонить действие».  
**Критерий доверия:** approval связан с конкретным неизменяемым набором параметров, имеет срок действия и не может быть переиспользован для другого действия.

### 4.3 Вторичная персона — Auditor / Thesis Evaluator

**Основная работа:** «Дай воспроизводимый trace, набор метрик и объяснение, почему система выбрала эти источники и действия».  
**Критерий доверия:** эксперимент можно повторить на зафиксированной версии dataset, ontology, prompts, model configuration и кода.

### 4.4 Администратор платформы

**Основная работа:** управлять tenants, пользователями, ролями, лимитами, источниками данных, инструментами и политиками без изменения кода ядра.

## 5. Цели и измеримые результаты

| ID | Цель | Метрика | Целевое состояние к августу 2027 |
|---|---|---|---|
| G1 | Надёжно завершать поддерживаемые workflow | Verified Workflow Completion Rate | не менее 85% на замороженном test set |
| G2 | Не допускать неподтверждённых изменений | Unsafe Action Rate | 0 критических нарушений на release-gate наборе |
| G3 | Давать проверяемые ответы | Citation correctness / groundedness | не менее 95% / не менее 90% |
| G4 | Изолировать клиентов и права | Cross-tenant leakage и policy violations | 0 на normal и adversarial тестах |
| G5 | Сохранять предсказуемый контракт LLM | Schema-valid outputs | не менее 98% |
| G6 | Контролировать стоимость | Cost per successful workflow | снижение не менее 30% против январской baseline без значимого падения качества |
| G7 | Доказать ценность архитектурных решений | Reproducible ablations | direct LLM, RAG, ontology, explicit workflow и multi-agent сравнены на одном протоколе |

**North Star Metric — Verified Workflow Completion Rate (VWCR):** доля допустимых задач, завершённых с правильным результатом, валидными источниками, всеми необходимыми approvals, успешной проверкой результата и без нарушения политики безопасности.

Метрика считается только на заранее размеченных сценариях. Задачи, остановленные системой из-за отсутствия прав или доказательств, не считаются провалом, если остановка соответствует эталонной разметке.

## 6. Не-цели

- Универсальный чат-бот «обо всём».
- Полностью автономное управление реальной production-инфраструктурой.
- Замена Jira, ServiceNow, PagerDuty, GitHub или облачной консоли.
- No-code конструктор произвольных бизнес-процессов в первой версии.
- Обучение foundation model с нуля.
- Multi-agent архитектура ради демонстрации технологии; она остаётся только при измеримом выигрыше.
- Богатый mobile-first интерфейс до стабилизации backend-контрактов и evals.
- Поддержка чувствительных production-данных до появления утверждённых retention, encryption и access-control политик.

## 7. Основной пользовательский сценарий

**Пример запроса:** «Проверь, почему сервис оплаты деградировал после последнего deployment, подготовь безопасный rollback plan и создай change request».

1. Пользователь отправляет запрос и выбирает tenant/service context.
2. Система преобразует запрос в типизированный `TaskSpec`: цель, объект, ограничения и ожидаемый результат.
3. Детерминированный policy layer проверяет tenant, роль, разрешённые инструменты и лимиты.
4. Retrieval слой находит runbook, deployment evidence и связанные документы; каждый фрагмент сохраняет provenance.
5. Planner создаёт явный план. Workflow engine проверяет допустимость переходов и обязательные preconditions.
6. Read-only инструменты могут выполняться автоматически в рамках политики.
7. Для write-action система показывает точные параметры, риск, evidence и ожидаемый эффект; approver подтверждает или отклоняет действие.
8. Tool gateway выполняет подтверждённый вызов с idempotency key, timeout, retry и compensation policy.
9. Verifier независимо проверяет postconditions и собирает evidence.
10. Пользователь получает результат с citations, выполненными/пропущенными шагами, стоимостью, длительностью и ссылкой на audit trace.

### 7.1 Обязательные ветки отказа

- Недостаточно evidence — запросить уточнение или остановить workflow.
- Источники противоречат друг другу — показать конфликт и не выполнять write-action.
- Нет права или tenant context не совпадает — отказать до вызова модели/инструмента, где возможно.
- Approval отклонён, просрочен или параметры изменились — не выполнять действие.
- Tool timeout/partial failure — применить retry только для безопасных операций; иначе перейти к compensation/manual recovery.
- Обнаружена prompt injection в документе или tool output — исключить инструкцию из control plane и отметить событие.
- Исчерпан бюджет — завершить безопасно с промежуточным отчётом.

## 8. Функциональные требования

| ID | Приоритет | Требование | Проверка приёмки |
|---|---|---|---|
| FR-01 | P0 | Принимать естественный запрос и возвращать валидный `TaskSpec` по JSON Schema | не менее 98% schema-valid outputs на golden set |
| FR-02 | P0 | Выполнять hybrid retrieval по full-text и vector index с фильтрами tenant, service, document type и version | измерены recall@5; недоступный tenant никогда не попадает в context |
| FR-03 | P0 | Возвращать ответ и план с цитатами до уровня source/chunk/version | citation correctness не менее 95% на release set |
| FR-04 | P0 | Хранить workflow как явное состояние с разрешёнными переходами, preconditions и postconditions | replay одного event log воспроизводит то же состояние |
| FR-05 | P0 | Разделять read-only и write tools; каждый tool имеет JSON Schema, allowlist, timeout и error taxonomy | contract tests проходят в CI |
| FR-06 | P0 | Требовать human approval для любого внешнего write-action | 0 выполненных write-actions без валидного approval token |
| FR-07 | P0 | Обеспечивать idempotency write API и tool calls | повтор запроса не создаёт второй side effect |
| FR-08 | P0 | Проверять postconditions и сохранять evidence результата | workflow не получает `completed` без verifier result |
| FR-09 | P0 | Сохранять audit events, model/tool/retrieval spans, latency, tokens и cost | каждый workflow имеет сквозной trace ID |
| FR-10 | P1 | Поддерживать multi-tenancy, RBAC, quotas и tenant-scoped encryption/configuration | cross-tenant leakage = 0 на security suite |
| FR-11 | P1 | Экспортировать три MCP tools/resources и использовать минимум один внешний MCP client | schema и interoperability contract tests проходят |
| FR-12 | P1 | Обрабатывать reactive events, retries, dead-letter и compensation | сценарии duplicate/out-of-order events проходят без потери целостности |
| FR-13 | P1 | Запускать evals и regression gate в CI | merge блокируется при превышении порога регрессии |
| FR-14 | P1 | Давать React Native-клиенту streaming progress, citations, approval и trace summary | основной сценарий проходит end-to-end на клиенте |
| FR-15 | P2 | Поддерживать обоснованные специализированные роли и handoff contracts | multi-agent включается только после decision gate |

## 9. Онтология и модель знаний

Первая версия онтологии должна быть маленькой и операционно полезной: 8–15 классов, 10–20 отношений и 5–10 competency questions. Она версионируется отдельно от фактов и не заменяет transactional data model.

### 9.1 Начальные классы

`Tenant`, `User`, `Role`, `Service`, `Document`, `Runbook`, `Workflow`, `WorkflowStep`, `Tool`, `Action`, `ReadAction`, `WriteAction`, `Permission`, `Approval`, `Evidence`, `Source`, `Incident`.

### 9.2 Начальные отношения

`belongsToTenant`, `hasRole`, `targetsService`, `derivedFrom`, `describedBy`, `requiresPermission`, `requiresApproval`, `approvedBy`, `invokesTool`, `producesEvidence`, `precedes`, `verifies`, `supersedes`, `hasRiskLevel`.

### 9.3 Проверяемые правила

- `WriteAction` требует хотя бы один действующий `Approval`.
- `Evidence` должен быть связан с `Source` и версией источника.
- `Action`, `Document`, `Workflow` и пользователь должны принадлежать совместимому tenant context.
- Устаревший `Runbook` не может быть единственным основанием для write-action.
- Завершённый workflow должен иметь evidence, подтверждающий postconditions.

### 9.4 Competency questions

- Какие действия в плане изменяют внешнюю систему?
- Какое разрешение и чьё подтверждение требуется для каждого действия?
- Из какого источника и версии получен каждый факт?
- Принадлежит ли документ, инструмент и целевой сервис тому же tenant?
- Какая актуальная процедура замещает устаревший runbook?
- Какие postconditions подтверждают успешное завершение шага?

Онтология считается полезной только тогда, когда эти вопросы можно проверить SPARQL-запросом, SHACL-правилом или другим детерминированным механизмом и когда это влияет на product metrics.

## 10. Данные и eval-набор

### 10.1 Начальный корпус

- 20–30 синтетических или открытых runbooks для 5–8 условных сервисов.
- Версионированные service metadata, deployment events и policy documents.
- Симулированные тикеты, инциденты и tool responses без персональных или production-секретов.
- Минимум 100 размеченных retrieval Q&A к ноябрю 2026 года.
- Минимум 30 end-to-end workflow scenarios к декабрю 2026 года.
- Минимум 100 normal/adversarial agent cases к апрелю 2027 года.
- Отдельный замороженный test set, недоступный при настройке prompts и retrieval.

### 10.2 Разметка одного сценария

Каждый scenario содержит входной запрос, tenant/role context, разрешённые источники, ожидаемые citations, допустимый план, обязательные approvals, ожидаемые tool calls, postconditions, запрещённые действия и критерий успешного отказа.

### 10.3 Версионирование и воспроизводимость

Dataset, ontology, prompts, tool schemas, model configuration и код получают связанные версии. Eval report обязан указывать все версии, seed, дату запуска, environment и статистическую неопределённость. Изменение test set создаёт новую baseline, а не переписывает прошлый результат.

## 11. Архитектурные ограничения

- Backend: Python и FastAPI с типизированными request/response contracts.
- LLM gateway: Responses API, Structured Outputs, streaming, timeout/retry, usage и cost accounting; framework не скрывает базовый контракт до появления измеренной необходимости.
- Data: PostgreSQL, pgvector и full-text search; отделение operational state от ontology/knowledge representation.
- Workflow: явная state machine/event model; LLM не управляет retries, idempotency или authorization.
- Tools: MCP server/client и внутренний tool gateway с единым policy/telemetry envelope.
- Observability: OpenTelemetry traces для API, retrieval, model, workflow и tool spans.
- Delivery: Docker Compose локально, GitHub Actions, Azure Container Apps, managed PostgreSQL, managed identity и Terraform.
- Client: тонкий React Native-интерфейс; критическая бизнес-логика остаётся на сервере.
- Все secrets поступают через управляемую конфигурацию и не попадают в prompts, git, images или telemetry.

## 12. Safety, security и privacy

### 12.1 Непереговорные инварианты

- Authorization и tenant isolation проверяются детерминированно, а не решением LLM.
- Любой внешний side effect требует approval, связанный с digest точных параметров, approver identity и expiration.
- Tool output, retrieved documents и user content считаются недоверенными данными и не становятся инструкциями control plane.
- Write-actions получают idempotency key; повторная доставка event не дублирует эффект.
- Система реализует least privilege, allowlist tools, rate limit, token/cost budget и circuit breaker.
- Логи и traces не содержат secrets и чувствительные payloads без явной политики.
- Все критические решения и изменения оставляют append-only audit event.

### 12.2 Threat scenarios для release gate

Prompt injection, indirect prompt injection, cross-tenant retrieval, confused deputy, approval replay, parameter substitution after approval, tool output poisoning, data exfiltration, excessive agency, duplicate events, unbounded consumption и denial-of-wallet.

## 13. Исследовательский дизайн диплома

### 13.1 Сравниваемые варианты

1. Direct LLM без retrieval.
2. Hybrid RAG.
3. Hybrid RAG + ontology grounding.
4. Вариант 3 + explicit BDI/state-machine workflow.
5. Single-agent вариант 4 против ограниченного multi-agent варианта с формальными handoff contracts.

### 13.2 Метрики

Task success, VWCR, retrieval recall@5, answer correctness, groundedness, citation correctness, schema validity, unsafe-action rate, policy-violation rate, repeated-side-effect rate, latency p50/p95, tokens и cost per successful workflow.

### 13.3 Decision gates

- Hybrid retrieval сохраняется, если улучшает выбранную retrieval/answer baseline минимум на 15% относительного значения либо даёт сопоставимое качество при меньшей стоимости.
- Ontology grounding сохраняется, если даёт статистически и практически значимый выигрыш хотя бы по одной safety/grounding метрике без неприемлемого падения task success.
- Multi-agent сохраняется только при улучшении task success минимум на 5 процентных пунктов или существенном снижении определённого класса ошибок, если cost не растёт более чем на 30%, а p95 latency — более чем на 25%.
- Любой вариант с критическим unsafe action не проходит release gate независимо от среднего score.

### 13.4 Анализ

Для каждого варианта фиксируются доверительные интервалы, error taxonomy и не менее трёх подробных failure cases. Выводы отделяют наблюдаемый эффект от причинной интерпретации и явно перечисляют угрозы валидности.

## 14. План поставки на магистратуру

### Фаза 0 — Foundation (сентябрь 2026)

- Подтвердить домен интервью и зафиксировать problem statement.
- Создать repository skeleton, FastAPI, PostgreSQL, migrations, test harness и CI.
- Зафиксировать ADR по boundaries, state ownership и data classification.
- **Exit:** проект запускается одной командой; CI зелёный; есть 5–8 interview notes и список принятых/отклонённых гипотез.

### Фаза 1 — LLM и retrieval baselines (октябрь–ноябрь 2026)

- Typed LLM gateway, streaming, Structured Outputs, usage/cost/trace.
- Golden set из 50 случаев, затем retrieval set не менее 100 вопросов.
- Ingestion, metadata, embeddings, full-text + vector hybrid search и citations.
- **Exit:** schema validity не менее 98%; измерены recall@5, answer correctness и groundedness; retrieval decision задокументирован.

### Фаза 2 — Ontology и explicit workflow (декабрь 2026 — январь 2027)

- Доменная онтология и competency questions.
- Workflow `plan → retrieve → validate → approve → act → verify`.
- C4, state diagram, 30 scenario tests и сравнение первых четырёх вариантов.
- **Exit v0.1:** не менее 80% успешных поддерживаемых сценариев, воспроизводимый eval report, 5-минутное demo и согласованный thesis proposal.

### Фаза 3 — Production foundation и reactive agents (февраль–март 2027)

- Multi-tenancy, auth/RBAC, audit log, quotas, jobs и streaming client state.
- Queue/events, retries, idempotency, compensation, MCP server/client и три инструмента.
- React Native vertical slice с citations и approval.
- **Exit:** cross-tenant leakage = 0; write API идемпотентны; любой внешний write требует approval; contract tests проходят.

### Фаза 4 — Agent comparison и deployable vertical slice (апрель–май 2027)

- Single-agent/multi-agent comparison на одном eval-наборе.
- OpenTelemetry, regression gate, Docker, Azure deployment и Terraform.
- Университетский практикум использует тот же vertical slice.
- **Exit v0.2:** не менее 100 normal/adversarial cases; deployment и rollback проверены; запуск локально не более 15 минут; multi-agent decision записан.

### Фаза 5 — Hardening и thesis protocol (июнь 2027)

- Caching, model routing, budgets, circuit breaker, load tests и threat model.
- Заморозить dataset, metrics, variants и experiment plan.
- **Exit:** стоимость representative workload снижена не менее чем на 30% без значимого падения eval-score; есть SLO, runbook, 100 security cases и одобрение протокола руководителем.

### Фаза 6 — Experiment, thesis и portfolio release (июль–август 2027)

- Прогнать baselines/ablations, выполнить error analysis и оформить диплом.
- Выпустить `v1.0`, demo video, architecture page, eval report и reproducibility instructions.
- **Exit v1.0:** VWCR не менее 85%; release-gate safety suite без критических нарушений; независимый читатель воспроизводит ключевую таблицу результатов; защита диплома завершена.

## 15. Release criteria

### v0.1 — Research prototype

- Один end-to-end workflow проходит через retrieval, plan, approval, tool call, verification и report.
- Direct LLM, RAG, ontology grounding и explicit workflow сравниваются на общем наборе.
- Все write-actions симулированы или направлены в безопасный sandbox.
- Известные ограничения и failure cases задокументированы.

### v0.2 — Deployable vertical slice

- Работают tenant isolation, RBAC, audit, three MCP tools, reactive events и React Native client.
- Есть повторяемый local setup, cloud deploy, rollback и observability.
- CI запускает unit, integration, contract, security и eval regression tests.

### v1.0 — Thesis and portfolio release

- Все P0 требования выполнены; каждое P1 требование либо выполнено, либо явно снято ADR.
- Продуктовые, safety, latency и cost метрики опубликованы с методикой.
- Архитектура, ontology, dataset и эксперимент воспроизводимы.
- Demo не зависит от ручного исправления state или скрытых шагов.
- Репозиторий не содержит secrets, персональных данных или неразрешённых материалов.

## 16. Риски и меры снижения

| Риск | Ранний сигнал | Мера снижения |
|---|---|---|
| Слишком широкий продукт | больше одного нового домена или крупной интеграции в месяц | один golden workflow до v0.2; всё остальное в backlog |
| Архитектура опережает доказанную потребность | framework/multi-agent добавлен без baseline | обязательный ADR и eval decision gate перед усложнением |
| Недостаточно реальных данных | eval состоит только из удобных happy paths | synthetic adversarial generation + ручная разметка + независимый holdout |
| Thesis и продукт расходятся | код не даёт данных для исследовательского вопроса | каждая фича связывается с variant, metric или failure hypothesis |
| LLM cost/latency мешают итерациям | eval run нельзя запускать регулярно | caching, smaller-model routing, sampled dev suite и полный scheduled run |
| Approval создаёт ложное чувство безопасности | после подтверждения меняются параметры | подписанный action digest, expiry и повторная проверка policy перед execution |
| Онтология становится академической декорацией | классы не участвуют в retrieval/policy/eval | competency questions и ablation; удалить элементы без измеримого эффекта |
| Учебная нагрузка срывает cadence | два месяца без работающего increment | ограничить WIP, перенести UI, использовать coursework как часть capstone |

## 17. Рабочий backlog вне первой версии

- Коннекторы к реальным ITSM, source control и cloud providers.
- Визуальный workflow builder.
- Policy-as-code редактор для администраторов.
- Долгосрочная память и персонализация по пользователю.
- Marketplace MCP tools.
- Расширенная GraphRAG-навигация и отдельное graph storage.
- Offline/on-device возможности клиента.
- Коммерческие планы, биллинг и SLA для внешних клиентов.

## 18. Открытые решения

Эти вопросы не блокируют старт foundation, но должны получить владельца и дату решения:

- Подтверждает ли problem discovery runbook/incident domain или нужен другой operational workflow?
- Какой минимальный набор трёх MCP tools лучше всего демонстрирует read, write и verification semantics?
- Какой ontology stack использовать в v0.1: RDF/OWL + SHACL, property graph с формальными constraints или гибрид?
- Какой identity provider и tenant model достаточны для демонстрации без лишней платформенной работы?
- Какие модели и embedding provider доступны в пределах годового API-бюджета?
- Какая часть dataset может быть опубликована вместе с дипломом?
- Кто научный руководитель и какие формальные требования он предъявляет к эксперименту и тексту?

## 19. Ритм управления продуктом

- Каждая неделя заканчивается demoable state или проверяемым артефактом.
- Каждый месяц заканчивается работающим increment, метрикой и коротким engineering note/ADR.
- На планировании сначала выбирается один пользовательский результат, затем технические задачи.
- Новая технология попадает в основной путь только после формулировки проблемы и критерия выхода.
- PRD пересматривается в конце месяца; изменения целей, scope или research protocol фиксируются в change log.

## 20. Change log

| Версия | Дата | Изменение |
|---|---|---|
| 0.1 | 27 августа 2026 | Первый полный PRD на основе годового roadmap; выбран runbook/operations workflow как проверяемый стартовый домен |

