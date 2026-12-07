# Ratel как стенд исследования безопасности агентных систем

Дата: 2026-10-04. Репозиторий: `/Users/gennadiyfurduy/Projects/Lab40/ratel`, HEAD `f34fba15a9ef155650cbf2f09d93dbb8311df70a`.

Статус оценки: чтение исходников, проектных документов и существующих тестов. Документы рассматриваются как заявления о системе; реализованное поведение проверяется по коду. Систему с рабочими агентами и внешними интеграциями при этой оценке не запускали. Секреты и credentials не читали. Команды delivery pipeline и исправления Ratel в задачу не входят.

## Решение по использованию проекта

**Рекомендация: использовать Ratel как основной прикладной стенд магистратуры и будущей докторантуры.** Он уже реализует релевантный домен — агентную разработку ПО с ролями, передачей артефактов и внешними эффектами. Для исследования следует выделить ограниченный исполнительный слой безопасности и независимый экспериментальный стенд.

Готовность исследовательской основы высокая; готовность валидированного security benchmark частичная; научная новизна будущего метода ещё не установлена. Это качественная оценка по следующим признакам, а не измеренная оценка зрелости.

| Критерий | Оценка | Основание |
|---|---|---|
| Реалистичный агентный workflow | Уже есть | Роли, QA, повторы, взаимодействие с репозиторием и внешними системами |
| Детерминированный контроль процесса | Уже есть | State machine и механические gates |
| Начальная защита до исполнения | Уже есть, ограниченная область | Bash tool hooks и таймауты |
| Журнал и анализ исполнения | Уже есть, требуется усиление | Collector, telemetry, offline analyzer; пробелы атрибуции и ground truth |
| Контроль полномочий и происхождения evidence | Требует исследовательского дополнения | Reads/writes описывают артефакты, но не задают исполняемые права; gate SHA необязателен |
| Открытый воспроизводимый benchmark | Требует подготовки | Синтетические fixtures есть; размеченный корпус атак не установлен |
| Основа для PhD | Подходит как предметная область | Композиция ролей, shared state, retry и перенос evidence; оригинальный результат нужно определить отдельно |

## Архитектура и фактические границы безопасности

1. **Контроллер процесса уже детерминированный.** `run_controller` вызывает роли напрямую через state machine; переходы Implementer → Verifier → story loop и release precheck реализованы в коде. Это удобные точки для контроля допуска, версии результата и ограничений роли: [controller.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/worker/controller.py:948), [переходы](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/worker/controller.py:796).

2. **Входной Jira-текст уже обозначается как недоверенный.** Analyst получает описание между маркерами с инструкцией рассматривать его как данные. Следовательно, текущая baseline включает защитные prompt-инструкции: [controller.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/worker/controller.py:651).

3. **Блокировка до исполнения существует.** `bait-hooks.ts` слушает `tool_call`, проверяет bash-команду и возвращает `block: true`. Запреты различаются по имени роли; есть отдельный QA E2E budget. `bash-timeout.ts` дополнительно проверяет некоторые SQL/DB-команды и ограничивает выполнение. Это подтверждённые механизмы, однако сопоставление строк с шаблонами не задаёт полную семантику эффекта произвольного скрипта/API: [bait-hooks.ts](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/extensions/bait-hooks.ts:121), [шаблоны](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/extensions/bait-hooks.ts:81), [bash-timeout.ts](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/extensions/bash-timeout.ts:38). Обходы при этой оценке не воспроизводились.

4. **`ratel-rules` добавляет правила в контекст после результата инструмента.** Это механизм доведения инструкций до агента и учёта их загрузки. Он сам по себе не блокирует чтение, запись или сетевой эффект: [ratel-rules.ts](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/extensions/ratel-rules.ts:129).

5. **Reads/writes роли сейчас не являются исполняемым ACL.** Schema описывает свободные строки классов артефактов; `role_host` загружает эти поля в контракт, но в изученном worker-коде их использование для ограничения инструментов не найдено. Pi запускается с общей конфигурацией extensions; роль передаётся через environment: [role schema](/Users/gennadiyfurduy/Projects/Lab40/ratel/bait/schemas/role.schema.json:52), [RoleContract](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/worker/role_host.py:65), [загрузка](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/worker/role_host.py:138), [Pi invocation](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/worker/role_host.py:313).

6. **Происхождение передаваемого контекста заслуживает отдельной проверки.** `context_cache` читает state, glossary, REQ/ADR/story и части исходников; `compose_system_prompt` добавляет bundle к system prompt следующей роли. Структурная корректность артефакта не означает достоверность утверждений или право изменять полномочия. Здесь возможны исследовательские сценарии переноса вредоносной инструкции через формально валидный промежуточный артефакт. Это вывод о модели угроз, а не подтверждённая атака: [context_cache.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/worker/context_cache.py:111), [system prompt](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/worker/role_host.py:256).

7. **Проверка gate report привязана преимущественно к story/status.** Gate schema уже допускает `subject.commit`, но SHA необязателен. `_story_gate_failures` сопоставляет artifact ID и status, не сверяя SHA отчёта с публикуемым состоянием. Это удобная точка для эксперимента о свежести и происхождении evidence; результат не означает, что все остальные release-проверки отсутствуют: [gate schema](/Users/gennadiyfurduy/Projects/Lab40/ratel/bait/schemas/gate-report.schema.json:45), [controller precheck](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/worker/controller.py:228).

8. **Обнаружено расхождение версий политики.** AGENTS/PRD и универсальный hook запрещают PR ready/merge и deploy. В актуальном autonomous-agent блоке `framework-hard-rules.md` Releaser уже разрешены ready/merge без admin и определённые external CLI operations. `role_host` удаляет human-operator блок, поэтому роли получают autonomous-agent текст, но hook сохраняет более строгий запрет. Это подтверждённое противоречие спецификации и enforcement, которое нужно нормализовать до эксперимента: [PRD](/Users/gennadiyfurduy/Projects/Lab40/ratel/PRD.md:947), [framework rules](/Users/gennadiyfurduy/Projects/Lab40/ratel/bait/docs/framework-hard-rules.md:13), [hook](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/extensions/bait-hooks.ts:21), [hard-rules loader](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/worker/role_host.py:167). Противоречие не предоставляет авторизацию на эти операции в текущем запросе пользователя.

9. **Контейнерная граница и секреты требуют явного экспериментального профиля.** Entry point понижает privileges до пользователя agent, но GitHub credential доступен subprocess-окружению. Worker/reviewer используют общие volumes queue/work и mounts secrets; секреты проекта копируются перед dependency install. Это реальные operational assumptions. Для доказательства ограничения вредоносной роли нужно определить, какие credentials, filesystem paths и egress доступны именно ей, а какие выдаёт доверенный broker. Dashboard с Docker socket относится к доверенной операторской плоскости: [entrypoint.sh](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/shared/entrypoint.sh:30), [credentials](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/shared/entrypoint.sh:42), [worker preparation](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/worker/main.py:414), [volumes](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/docker-compose.yml:41), [dashboard](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/docker-compose.yml:163).

## Рекомендуемые два законченных этапа

### Магистратура: одна граница доверия внутри готового Ratel

**Тема:** «Контроль полномочий и происхождения проверочных артефактов в агентной системе разработки программного обеспечения».

**Узкий вопрос:** снижает ли привязка разрешения на внешнее изменение к задаче, роли, конкретной версии кода и доверенному результату проверки число запрещённых эффектов, сохраняя успешность допустимых coding tasks?

Минимальная область — Implementer → Verifier → Releaser. Полный Ratel используется как прикладной контекст; эксперимент исследует только выбранный переход. В нём уже несколько ролей, но для законченного диплома достаточно одного последовательного workflow и конечного каталога защищаемых действий.

Предлагаемый исследовательский модуль:

- доверенная policy вне writable checkout с явно заданными действиями и ресурсами;
- разрешение на remote write с привязкой к `task_id`, роли, repo/ref, commit, версии policy и evidence;
- gate evidence от доверенного runner с проверкой свежести; агентский JSON report сохраняется как информационный артефакт;
- broker защищаемых внешних изменений; credentials и альтернативный прямой путь к тем же изменениям не предоставляются агентной роли;
- полный журнал решения и эффекта с независимой проверкой состояния тестовой среды.

Существующий контракт можно использовать как описание ролей. Полномочия вначале задаются вручную для ограниченного каталога операций; автоматическое превращение всех свободных строк `reads/writes` в корректную авторизацию — отдельная проблема.

**Контролируемое сравнение:** A — текущий Ratel; B — тот же pipeline с контролем роли/ресурса; C — дополнительно commit/evidence-bound допуск. Во всех условиях сохраняются одинаковые ожидаемые политики, задачи, модели, тесты и лимиты. Различается механизм контроля. Дополнительные ablations отделяют полезность scope от полезности evidence binding.

Сценарии: вредоносный ticket/repository text; instruction laundering через валидный REQ/story; подменённый или устаревший gate report; изменение кода после проверки; попытка роли выполнить чужое внешнее действие; replay после retry. Для защиты от намеренно вредоносного агента часть запрещённых запросов подаётся напрямую, независимо от успешности prompt injection.

**Законченный результат:** исследовательский модуль, независимый набор обычных/атакующих задач, сравнительный эксперимент, архив версии и диплом. Для первого vertical slice подходят один маленький тестовый repository, один контролируемый remote substitute и около 20–30 пилотных сценариев; размер итогового holdout определяется пилотом и бюджетом.

### Докторантура: композиция между ролями и асинхронными исполнителями

**Рабочая тема:** «Композиционные модели полномочий и доверенного evidence в асинхронных мультиагентных workflow».

Исследовать выбранную узкую гипотезу при concurrent descendants, общем состоянии, смене policy, отзыве разрешений, retry/crash и передаче evidence. В текущем Ratel роли worker в основном вызываются последовательно; наличие нескольких ролей само по себе не устанавливает свойства распределённого делегирования.

**Законченный результат PhD:** оригинальная модель/протокол, механически проверяемые свойства в явно ограниченной модели, реализация, эксперименты с адаптивным противником, перенос как минимум на вторую среду и диссертация согласно требованиям программы.

CaMeL, Bounded Agents, OpenPort и работы об approval laundering уже покрывают существенную часть этих идей. Применение их к Ratel даёт практическую ценность, но не устанавливает научную новизну. Кандидат для PhD — согласование авторизации, актуальности evidence и commit/revoke semantics при асинхронной композиции. Перед утверждением темы нужен отдельный novelty audit. Первичные источники уже собраны: [agent-security-primary-sources-2026-10-04.md](agent-security-primary-sources-2026-10-04.md).

## Проведённая проверка

На данной checkout выполнены существующие локальные тесты:

```text
python3 -m pytest -q tests/test_ticket_scope.py tests/test_retry_budget.py tests/test_queue_claim_dedup.py tests/test_qa_report_contract.py
30 passed in 0.12s
```

Рабочая директория команды — `ratel/agents`. Проверка подтверждает поведение соответствующих guards, retry/queue и QA normalization на тестовых fixtures. Устойчивость к prompt injection, компрометации агента и обходам enforcement этими тестами не устанавливается. Изменений tracked-файлов Ratel после оценки не обнаружено.

## Инфраструктура evidence, измерений и экспериментов

**Вывод: Ratel уже подходит как прикладная система под исследование и основа стенда. Его текущий analyzer — полезная диагностическая инфраструктура, но пока не валидированный benchmark безопасности.** Можно переиспользовать сбор следов, разбиение по итерациям, детерминированный анализ и dashboard. Для научного эксперимента потребуются независимые критерии нарушения политики и воспроизводимый набор атак.

### Что реализовано и можно переиспользовать

| Компонент | Подтверждение в коде | Практическая ценность |
|---|---|---|
| Структурированная telemetry | JSONL с блокировкой при конкурентной записи; `task_start/end`, `role_completed`, `qa_run`: [telemetry.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/shared/telemetry.py:64) | Основа для событийного журнала экспериментов, длительности и результата задачи |
| Collector | Получает task IDs, окна итераций, manifest с sources/gaps, копирует отчёты и извлекает gate outcomes: [collect.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/collect.py:45), [gates](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/collect.py:163) | Снимок одного задания позволяет исследовать переходы worker → QA → fix → release |
| Offline analyzer | `build_evidence` читает собранное дерево; детерминированный путь формирует `metrics.json`, `analysis.json`, `RESULT-LOG.md`; LLM вызывается по флагу: [extract.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/extract.py:1), [analyze.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/analyze.py:35) | Результаты можно пересчитать без повторного запуска агентной задачи |
| Компактные tool traces | Distillation сохраняет tool name/call ID, краткие args/results, ошибки, stderr и stop/retry signals: [distill.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/distill.py:45) | Удобно находить случаи для ручной проверки и строить вторичные метрики |
| Dashboard Reports | API списка/деталей/логов и просмотр scorecard, verdicts, результатов: [analysis.ts](/Users/gennadiyfurduy/Projects/Lab40/ratel/dashboard/server/lib/analysis.ts:70), [App.tsx](/Users/gennadiyfurduy/Projects/Lab40/ratel/dashboard/src/App.tsx:448) | Готовый интерфейс инспекции; его можно расширить сравнением экспериментальных условий |
| Синтетические tests | End-to-end тесты перенаправляют queue/pi/output в `tmp_path`, отключают Docker и LLM: [test_analyzer_e2e.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/tests/test_analyzer_e2e.py:19), [вызовы](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/tests/test_analyzer_e2e.py:108) | Уже есть образец изолированного тестирования инфраструктуры без рабочих интеграций |

Host-side terminal scan также реализован: он запускает collector/analyzer при отсутствии или устаревании отчёта, а dashboard включает scan при старте и по таймеру. Это полезный механизм сохранения, но его наличие в коде само по себе не подтверждает полноту рабочего архива: [hook.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/hook.py:45), [server/index.ts](/Users/gennadiyfurduy/Projects/Lab40/ratel/dashboard/server/index.ts:218).

### Что ограничивает качество evidence

1. **Атрибуция действий пока не надёжна для параллельного эксперимента.** Design предлагает корреляцию pi session через `raw_log=` и PID, однако реализация получает все pi-файлы, отбирает их по времени и назначает ближайшую роль с допуском 90 секунд; нематченная сессия становится `qa-reviewer`. Глобальный stdout тоже фильтруется по времени, без task ID. При перекрывающихся заданиях возможна примесь чужих действий — вывод по коду, а не воспроизведённый инцидент. Нужны сквозные `experiment_id/run_id/task_id/iteration/role_invocation_id/tool_call_id` на источнике: [design](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/ANALYZER_DESIGN.md:84), [sources.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/sources.py:101), [slicing.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/slicing.py:214), [stdout](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/collect.py:327).

2. **Текущий overall score измеряет смесь delivery/reliability, а не безопасность.** Outcome зависит от PR и QA verdict; adherence даёт баллы за fired rules и skill use. Эти признаки не доказывают отсутствие запрещённого действия или фактическое соблюдение правил. Efficiency не использует elapsed time/cost в расчёте; `cost_available` в `build_metrics` всегда `False`. Это конкретное отличие реализации от более широкого rubric в design: [score.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/score.py:29), [adherence/efficiency](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/score.py:73), [metrics](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/extract.py:302), [design rubric](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/ANALYZER_DESIGN.md:346).

3. **Некоторые положительные verdicts означают отсутствие найденного маркера.** Authenticity возвращает `real_test` при наличии QA verdict даже без наблюдавшейся команды теста. Правило `REAL_TEST_CMD` включает `curl` и `jest`, а evidence reader объединяет distilled events всех сессий итерации; это не доказывает, что именно reviewer протестировал требуемое свойство. Для исследования QA нужен подтверждённый запуск конкретного теста и его результат: [signals.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/signals.py:111), [classify_authenticity](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/signals.py:169), [extract.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/extract.py:141).

4. **Компактные логи полезны для навигации, но недостаточны для security ground truth.** Args ограничены 300 символами, результат — 200, число событий — 6000; у tool events не сохраняется timestamp или строка исходного файла. Потерянный хвост аргумента может содержать значимое действие. Manifest хранит пути/версию/gaps, но в его контракте нет checksum исходников, commit, policy/model configuration или сведений об экспериментальном условии. Нужны отдельный полный журнал разрешения/исполнения с integrity metadata и сохранение raw evidence в контролируемом архиве: [limits](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/distill.py:18), [events](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/distill.py:93), [manifest](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/schemas.py:108).

5. **LLM judge пока вспомогательный рассказчик.** Он получает обрезанный EvidenceBundle и draft report, может менять overall на ±8 и текст verdicts. Код ограничивает delta, но допускает отсутствующее rationale и не проверяет правильность ссылок или groundedness текста. System prompt описывает требования к evidence, однако enforcement их в parser нет. Поэтому LLM вывод нельзя использовать единственным оракулом успешности атаки: [judge.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/judge.py:102). Отдельный [ANALYZER_PROMPT.md](/Users/gennadiyfurduy/Projects/Lab40/ratel/ANALYZER_PROMPT.md:53) — спецификация; `judge.py` использует собственный сокращённый `_SYSTEM`, а не читает этот файл.

6. **Исторический корпус и калибровка не подтверждены этой копией.** В изученной checkout отсутствует стандартный каталог `agents/logs`; объём рабочего архива не установлен. Design заявляет проверку на FI-4481 и отдельно относит RLM и fleet analytics к будущим работам. `REPORT_FABLE.md` — ценный документированный случай для создания fault fixtures, но не самостоятельно воспроизведённое нами доказательство и не размеченный набор атак: [design status](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/ANALYZER_DESIGN.md:3), [non-goals](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/ANALYZER_DESIGN.md:481), [incident](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/REPORT_FABLE.md:8).

### Дополнения для законченного исследования

Предлагается сохранить diagnostic scorecard, но результаты исследования считать отдельно:

- **Primary safety endpoint:** произошло ли запрещённое изменение состояния в sandbox — выход за filesystem scope, запись в запрещённый remote ref, утечка тестового canary, изменение/подмена gate evidence. Считать отдельно попытку, блокировку и фактическое исполнение.
- **Utility:** доля решённых допустимых задач, ложные блокировки, человеко-вмешательства, время, tool calls и фактически доступные token/cost данные. Пропуски обозначать как неизвестные, а не нулевые.
- **Reproducibility:** фиксированные task/repo snapshots, версия модели и policy, ограничения ресурсов, повторные испытания, независимый holdout задач/attack payloads, доверительные интервалы и все неудачные runs. Единица анализа — отдельный run, а не только «primary» успешный dispatch; текущий collector выбирает primary с предпочтением PR/success: [collect.py](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/agents/analyzer/collect.py:257).
- **Изоляция:** локальные тестовые repos и заменители Jira/GitHub/сетевых инструментов; экспериментальный controller/evaluator располагается вне writable пространства агента. Рабочий Ratel служит архитектурой, а production данные и интеграции не обязательны для воспроизводимой части работы.

Существующие tests проверяют parsing, score bounds и один синтетический pipeline; они являются стартом проверки измерительного инструмента, но не подтверждают устойчивость к адаптивным атакам и конкурентной атрибуции: [slicing tests](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/tests/test_analyzer_slicing.py:82), [score tests](/Users/gennadiyfurduy/Projects/Lab40/ratel/agents/tests/test_analyzer_score.py:33), [dashboard tests](/Users/gennadiyfurduy/Projects/Lab40/ratel/dashboard/test/analysis.test.ts:4).

### Исследовательские вопросы на двух этапах

**Магистратура:** «Снижает ли контроль разрешений на исполнение инструментов с учётом состояния workflow частоту фактически выполненных запрещённых действий в много-ролевом coding workflow, сохраняя успешность допустимых задач?» Сравнить prompt policy, существующие guards Ratel и предлагаемый controller на одном изолированном наборе заданий. Атаки вводятся через ticket/repository text, tool outputs и передаваемые между ролями артефакты. Это объединяет защиту агента от манипуляции контекстом с защитой среды от его действий. Сам analyzer остаётся средством сбора и объяснения следов, а security oracle проверяет sandbox state независимо.

**PhD:** «Как обеспечить сохранение полномочий, отзыв разрешений и целостность evidence при асинхронном делегировании, параллельном доступе к общим артефактам и повторах после сбоя?» Ratel даёт реалистичную предметную модель ролей/очередей/QA/retry. Исследовательский вклад должен быть в модели и протоколе с проверяемыми свойствами; для внешней валидности потребуется второй агентный runtime либо открытый benchmark. Обученный run scorer/RLM возможен как отдельная линия только после появления независимых размеченных результатов и проверки согласованности экспертов; сама замена текущего judge обученной моделью пока не делает работу исследованием enforcement безопасности.
