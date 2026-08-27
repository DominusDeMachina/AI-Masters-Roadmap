# Оценка магистратуры ФМИ Пловдив: «Софтуерни технологии … системи с изкуствен интелект»

Дата проверки источников: **27 августа 2026 г.**

## Короткий вывод

По опубликованному учебному плану это не широкая современная магистратура по machine learning / data science. Её ядро — **программная инженерия, классические интеллектуальные агенты, онтологии и семантические технологии**. Для такого профиля программа выглядит осмысленно. Как самостоятельная подготовка современного ML-инженера, GenAI/LLM-инженера или ML-исследователя она оставляет крупные пробелы: в обязательной части не видны вероятность и статистика, линейная алгебра и оптимизация, систематический курс ML/DL, работа с реальными датасетами и экспериментальная методология, ML-specific MLOps, responsible AI, а также обязательная исследовательская работа.

Ориентировочная пригодность **по содержанию опубликованных документов**, а не по репутации преподавателей:

| Цель студента | Оценка соответствия | Почему |
|---|---:|---|
| Разработка систем на основе онтологий, semantic web, BDI/reactive/multi-agent подходов | **7/10** | Это центральная специализация плана; есть проект и программные архитектуры. |
| Backend/software engineer с доменной специализацией в классическом AI | **6/10 для плана 2025/26** | Сильный блок архитектур, серверных приложений, контейнеров и БД; с 2026/27 этот блок в специализирующем году заменён агентными дисциплинами. |
| Современный ML engineer | **3/10** | Нет обязательной сквозной подготовки от данных и обучения модели до deployment/monitoring; общий контейнерный и серверный фундамент сам по себе этого не заменяет. |
| ML/AI researcher, подготовка к сильной PhD | **2.5/10** | Дипломная работа возможна, но не обязательна; в плане не видны research methods, экспериментальный дизайн, воспроизводимость и математическая глубина ML. |
| GenAI/LLM engineer | **2/10** | В обязательных дисциплинах не названы transformers, foundation models, RAG, fine-tuning, LLM evaluation, safety/guardrails или observability. |

Эти оценки — **вывод из названий, ECTS и официального описания**, а не утверждение, что отдельных тем точно нет внутри силлабусов. Перед поступлением нужно запросить подробные syllabi и гарантированный список элективов.

## 1. Что именно содержат три переданные страницы

Три ссылки — не три разных программы:

1. [Учебный план программы на 1 год, набор 2025/26](https://fmi-plovdiv.org/index.jsp?id=5010&ln=1).
2. [Расписание зимнего семестра 2025/26](https://fmi-plovdiv.org/index.jsp?id=5060&ln=1) для одногодичной программы и второго года двухгодичной.
3. [Расписание летнего семестра 2025/26](https://fmi-plovdiv.org/index.jsp?id=5126&ln=1) для той же группы.

Полный первый год двухгодичного маршрута находится на отдельной официальной странице: [учебный план на 2 года, набор 2025/26](https://fmi-plovdiv.org/index.jsp?id=5011&ln=1). Именно он нужен, чтобы корректно оценить маршрут выпускника не-IT направления.

На переданных страницах нет ссылок на отдельные PDF: учебный план и квалификационная характеристика встроены в HTML.

## 2. Проверенные факты о программе 2025/26

### Название, статус и длительность

Официальное болгарское название в плане 2025/26: **„Софтуерни технологии със специализация системи с изкуствен интелект“** — примерно «Программные технологии со специализацией “Системы с искусственным интеллектом”». Направление — **4.6 Информатика и компьютерные науки**, степень — **магистр**, профессиональная квалификация — **информатик**, форма — **очная / редовна**. План утверждён академическим советом 28 апреля 2025 г. и действует с 2025/26 учебного года. Источник: [официальный план на 1 год](https://fmi-plovdiv.org/index.jsp?id=5010&ln=1).

Длительность зависит от предыдущего образования:

- **1 год / 2 семестра** — для бакалавров направления «Информатика и компьютерные науки»;
- **2 года / 4 семестра** — для бакалавров всех других специальностей; первый год даёт базовый CS-фундамент, второй совпадает с одногодичной специализацией.

Источники: [официальный план на 1 год](https://fmi-plovdiv.org/index.jsp?id=5010&ln=1), [официальный план на 2 года](https://fmi-plovdiv.org/index.jsp?id=5011&ln=1).

### Приём и исходные предположения

Опубликованные специальные условия приёма:

- завершённая предыдущая степень высшего образования;
- средний балл диплома не ниже болгарской оценки **„Добър“** («хорошо»);
- конкурс проводится **по документам**;
- признание предшествующего обучения идёт по стандартному административному порядку Пловдивского университета.

Явного вступительного экзамена, интервью, портфолио, проверки программирования, математики или английского в квалификационной характеристике не указано. Для одногодичного маршрута программа фактически предполагает, что CS-бакалавр уже принёс с собой базовые алгоритмы, программирование и математические основы; двухгодичный маршрут добавляет мостовой CS-год. Источник фактов: [официальная квалификационная характеристика и план](https://fmi-plovdiv.org/index.jsp?id=5010&ln=1).

### Цели и профиль выпускника

Официально программа ставит задачу углубить знания по применению программных технологий в AI-системах, прежде всего для:

- агентно-ориентированных приложений;
- интеграции с semantic web;
- работы с распределёнными данными, представленными как онтологии;
- проектно-ориентированного, blended и self-paced обучения.

Заявленные результаты обучения сформулированы широко: внедрять программные продукты и информационные системы, применять новые информационные технологии, моделировать и создавать приложения, логически моделировать процессы, работать в команде, самостоятельно искать знания, использовать языки и интернет-среды программирования, интегрировать БД в web-среду. Выпускник должен быть готов разрабатывать ПО для разных прикладных областей; также заявлена возможность продолжить обучение в докторантуре и работать преподавателем или научным сотрудником. Источник: разделы «Профил на специалността», «Основни резултати от обучението» и «Професионален профил» в [официальном плане](https://fmi-plovdiv.org/index.jsp?id=5010&ln=1).

## 3. Полный учебный план и ECTS, версия 2025/26

### Одногодичный маршрут / второй год двухгодичного

| Семестр | Обязательная единица | ECTS |
|---|---|---:|
| 1 | Софтуерни архитектури / Software architectures | 5 |
| 1 | Контейнеризация и оркестрация / Containerization and orchestration | 4 |
| 1 | Софтуерни инструменти / Software tools | 4 |
| 1 | Сървърни приложения / Server applications | 7 |
| 1 | Интеграция с бази от данни / Database integration | 6 |
| 1 | Избираема дисциплина №1 / Elective 1 | 4 |
|  | **Итого, семестр 1** | **30** |
| 2 | Интелигентни агенти / Intelligent agents | 5 |
| 2 | Онтологично инженерство / Ontology engineering | 5 |
| 2 | Интелигентни софтуерни архитектури / Intelligent software architectures | 5 |
| 2 | Избираема дисциплина №2 / Elective 2 | 5 |
| 2 | Практикум по практически проект / Practical-project practicum | 3 |
| 2 | Письменный государственный экзамен **или** защита дипломной работы | 15 |
|  | **Итого, семестр 2** | **38** |
|  | **Итого за программу** | **68** |

Опубликованная трудоёмкость: 380 аудиторных часов, 2 280 часов общей нагрузки, 68 ECTS. Элективы в плане и расписании обозначены только как «№1» и «№2»; их конкретные названия и гарантированная доступность для этой программы на этих страницах не раскрыты. Источник: [план 2025/26](https://fmi-plovdiv.org/index.jsp?id=5010&ln=1).

### Дополнительный первый год двухгодичного маршрута

| Семестр | Дисциплина | ECTS |
|---|---|---:|
| 1 | Операционни системи / Operating systems | 6 |
| 1 | Структури от данни и програмиране / Data structures and programming | 6 |
| 1 | Обектноориентирано програмиране / Object-oriented programming | 6 |
| 1 | Дискретна математика / Discrete mathematics | 6 |
| 1 | Практикум по уеб програмиране / Web-programming practicum | 6 |
|  | **Итого, семестр 1** | **30** |
| 2 | Изкуствен интелект / Artificial intelligence | 6 |
| 2 | Софтуерни технологии / Software technologies | 6 |
| 2 | Компютърни мрежи и комуникации / Computer networks and communications | 6 |
| 2 | Бази от данни / Databases | 6 |
| 2 | Практикум по Java / Java practicum | 6 |
|  | **Итого, семестр 2** | **30** |
|  | **Итого за мостовой год** | **60** |

Вместе со специализирующим годом официальный двухгодичный план даёт **128 ECTS**, 725 аудиторных часов и 3 840 часов общей нагрузки. Источник: [план 2025/26 на 2 года](https://fmi-plovdiv.org/index.jsp?id=5011&ln=1).

### Реальный формат расписания

Хотя форма официально называется очной, фактические занятия 2025/26 сгруппированы в длинные **субботне-воскресные блоки**:

- зимний семестр: занятия с 18 октября 2025 г. по 18 января 2026 г., обычно 09:00–17:30; экзамены с 31 января по 21 февраля — [официальное зимнее расписание](https://fmi-plovdiv.org/index.jsp?id=5060&ln=1);
- летний семестр: занятия с 7 марта по 7 июня 2026 г., обычно 09:00–17:30; экзамены и пересдачи с 13 по 27 июня — [официальное летнее расписание](https://fmi-plovdiv.org/index.jsp?id=5126&ln=1).

Такой формат удобен работающему студенту, но высокая концентрация занятий повышает значение самостоятельной работы и качества проектов. На летней странице есть явная административная опечатка — дата **31.06.2026**, которой не существует; это не влияет на содержание программы, но дату конкретного занятия следует уточнить.

## 4. Важная актуализация: программа изменилась с 2026/27

На текущей [странице учебных планов](https://fmi-plovdiv.org/index.jsp?id=1388&ln=1) программа для набора 2026/27 уже называется **„Софтуерни технологии за системи с изкуствен интелект“** и имеет новые [одногодичный](https://fmi-plovdiv.org/index.jsp?id=5245&ln=1) и [двухгодичный](https://fmi-plovdiv.org/index.jsp?id=5246&ln=1) планы. Они утверждены в июне 2026 г.; принятие новых планов также зафиксировано в [протоколе факультетского совета №33 от 24.06.2026](https://fmi-plovdiv.org/index.jsp?id=5237&ln=1).

Новый специализирующий год:

| Семестр | Дисциплина | ECTS |
|---|---|---:|
| 1 | Насоки и състояние на съвременния изкуствен интелект / Directions and state of modern AI | 4 |
| 1 | Теоретични основи на системи с изкуствен интелект / Theoretical foundations of AI systems | 6 |
| 1 | Интелигентни BDI агенти / Intelligent BDI agents | 5 |
| 1 | Онтологично инженерство / Ontology engineering | 5 |
| 1 | Интелигентни софтуерни архитектури / Intelligent software architectures | 5 |
| 1 | Elective 1 | 5 |
|  | **Итого, семестр 1** | **30** |
| 2 | Разработване на реактивни агенти / Developing reactive agents | 5 |
| 2 | Реактивни агентни архитектури / Reactive agent architectures | 5 |
| 2 | Технологии и средства за изграждане на многоагентни приложения / Technologies and tools for multi-agent applications | 5 |
| 2 | Elective 2 | 5 |
| 2 | Practical-project practicum | 3 |
| 2 | Государственный экзамен или дипломная работа | 15 |
|  | **Итого за год** | **68** |

Мостовой первый год двухгодичной версии остаётся тем же 60-ECTS CS-блоком, а общий объём составляет 128 ECTS. Источник: [план 2026/27 на 2 года](https://fmi-plovdiv.org/index.jsp?id=5246&ln=1).

**Вывод из изменения:** новая программа стала ещё более сфокусированной на классических BDI/reactive/multi-agent системах. В названии «современный AI» появился отдельный обзорный курс, но из обязательного специализирующего года исчезли контейнеризация, серверные приложения и интеграция БД; при этом в названиях обязательных дисциплин по-прежнему не видны ML/DL, probabilistic ML, NLP/CV, foundation models, RAG, MLOps или responsible AI. Поступающему в 2026/27 нельзя считать расписания 2025/26 точным описанием будущего набора.

У факультета при этом уже появлялись современные общие элективы: «Въведение в генеративния изкуствен интелект», «Основи на големите езикови модели», «Основи на невронните мрежи» и проектный курс «Интегриране на ИИ в софтуерни приложения» с локальными моделями и API OpenAI, Anthropic и Gemini. Источник: [официальное объявление элективов 2025/26](https://fmi-plovdiv.org/news.jsp?ln=1&newsId=2813&newsPageNumber=1). Это положительный сигнал, но опубликованный план 2026/27 не связывает слоты Elective 1/2 с конкретными курсами и не гарантирует, что они будут запущены и доступны этой магистерской группе. Если два современных AI-электива подтвердят письменно, оценка GenAI-компонента программы станет заметно выше.

## 5. Внешние ориентиры для сравнения

### Академический минимум: ACM/IEEE-CS/AAAI CS2023

[Computer Science Curricula 2023 — Final Report](https://ieeecs-media.computer.org/media/education/reports/CS2023.pdf) выпущен совместной группой ACM, IEEE Computer Society и AAAI в январе 2024 г.; официальный сайт фиксирует одобрение тремя организациями в январе–феврале 2024 г. ([официальная страница CS2023](https://csed.acm.org/)). Это **бакалаврский минимум**, поэтому AI-магистратура должна его не просто повторять, а углублять.

В AI knowledge area CS2023 входят introduction/fundamental issues, search, knowledge representation and reasoning, machine learning, applications and societal impact; далее — probabilistic reasoning, planning, logical reasoning, agents, NLP, robotics и computer vision. ML-блок включает supervised/unsupervised/reinforcement learning, регрессию, классификацию, кластеризацию, preprocessing/feature representations, bias–variance/regularization, train/validation/test и метрики, cross-validation, gradient-based optimization, ensembles, neural/deep learning, CNN, recurrent/generative networks, transformers, Bayesian learning, практическое сравнение алгоритмов на real-world data, а также bias, privacy, fairness и explainability. Математические зависимости включают вероятность и статистику; linear algebra рекомендуется.

Критерий для магистратуры: есть ли не только терминология, а математическое понимание, реализация, работа с данными, корректная оценка моделей и анализ ограничений.

### Уровень самостоятельности: SFIA 9

[SFIA 9](https://sfia-online.org/en/sfia-9), опубликованная в октябре 2024 г., задаёт наблюдаемые профессиональные результаты. Релевантные официальные навыки: [Machine learning — MLNG](https://sfia-online.org/en/sfia-9/skills/machine-learning), [Data science — DATS](https://sfia-online.org/en/sfia-9/skills/data-science), [Formal research — RSCH](https://sfia-online.org/en/sfia-9/skills/formal-research), [AI and data ethics — AIDE](https://sfia-online.org/en/sfia-9/skills/ai-data-ethics).

Разумный минимум для выпускника магистратуры — evidence уровня 3 с движением к уровню 4:

- готовить данные, обучать, оптимизировать и валидировать модели;
- deploy/monitor и сообщать ограничения;
- самостоятельно выбирать технику и анализировать проблемы production-модели;
- строить research plan, применять стандартные методы, документировать methodology/findings/conclusions и готовить material publication quality;
- оценивать этические и regulatory risks и документировать mitigation.

### Современный production ML: Google и AWS

[Google Cloud Professional Machine Learning Engineer](https://cloud.google.com/learn/certification/machine-learning-engineer) и официальный [exam guide, версия от 1 июня 2026 г.](https://services.google.com/fh/files/misc/professional_machine_learning_engineer_exam_guide_english_new.pdf) охватывают data/model collaboration, масштабирование прототипов, serving, ML pipelines и monitoring. В рамку входят Python/SQL, data preparation, experiment tracking, model artifacts/versioning/lineage, predictive и GenAI evaluation, distributed training, fine-tuning foundation models, batch/online serving, containers/registry, A/B и canary rollout, CI/CD/CT, retraining, drift/skew, security, explainability и prompt/context engineering.

Независимая lower-bound проверка — [AWS Certified Machine Learning Engineer Associate MLA-C01](https://docs.aws.amazon.com/aws-certification/latest/machine-learning-engineer-associate-01/machine-learning-engineer-associate-01.html): data preparation 28%, model development 26%, deployment/orchestration 22%, monitoring/maintenance/security 24%. Это vendor-specific инженерные benchmarks, а не замена академической теории, но они хорошо показывают полноту современного ML lifecycle.

### Современные AI agents ≠ только классические BDI/reactive agents

[Microsoft AI-103 study guide](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-103), обновлённый 14 апреля 2026 г., полезен как узкий современный gap-check: LLM/SLM и multimodal model selection, RAG/retrieval, hallucination/relevance/quality/safety evaluation, guardrails, provenance, tracing, approval flows, tools, memory, multi-agent orchestration, observability, security и CI/CD.

Это не делает классические BDI, reactive и ontology подходы устаревшими или бесполезными. Но совпадение слова «agents» не доказывает подготовку к LLM-agent engineering; по опубликованному плану доказательств второго нет.

## 6. Сильные стороны: факты и выводы

### 6.1. Ясная ниша вместо случайного набора AI buzzwords

**Факт:** обязательное ядро включает intelligent agents, ontology engineering и intelligent software architectures; в плане 2026/27 оно уточнено до BDI, reactive и multi-agent systems. Источники: [план 2025/26](https://fmi-plovdiv.org/index.jsp?id=5010&ln=1), [план 2026/27](https://fmi-plovdiv.org/index.jsp?id=5245&ln=1).

**Вывод:** для студента, который осознанно интересуется symbolic AI, semantic technologies, knowledge representation и multi-agent systems, программа имеет более выраженную идентичность, чем универсальная «AI» магистратура с поверхностным охватом всего.

### 6.2. Хорошая software-engineering база в связанном плане 2025/26

**Факт:** 2025/26 содержит software architectures, containers/orchestration, software tools, server applications и DB integration; двухгодичный маршрут добавляет OS, networks, data structures, OOP, databases, Java и web. Источники: [1 год](https://fmi-plovdiv.org/index.jsp?id=5010&ln=1), [2 года](https://fmi-plovdiv.org/index.jsp?id=5011&ln=1).

**Вывод:** это полезная база для создания настоящих программных систем, а не только notebook-моделей. Она особенно ценна для кандидата без сильного CS-бэкграунда. Однако в новом специализирующем плане 2026/27 часть этой силы больше не является обязательной для одногодичного маршрута.

### 6.3. Проект и возможность thesis

**Факт:** есть 3-ECTS practicum по практическому проекту и 15 ECTS на государственный экзамен или дипломную работу. Источник: [официальный план](https://fmi-plovdiv.org/index.jsp?id=5010&ln=1).

**Вывод:** программа предусматривает пространство для интеграции знаний. Если студент выберет диплом, сильного руководителя и тему с реальными данными/экспериментами, он может частично компенсировать пробелы формального плана. Но thesis не обязательна и проект сравнительно мал по ECTS.

### 6.4. Совместимость с работой

**Факт:** расписание организовано длинными блоками по выходным. Источники: [зима](https://fmi-plovdiv.org/index.jsp?id=5060&ln=1), [лето](https://fmi-plovdiv.org/index.jsp?id=5126&ln=1).

**Вывод:** это практично для работающего специалиста и может дать возможность параллельно набирать индустриальный опыт. Обратная сторона — меньше регулярного распределённого контакта и большая зависимость от самостоятельного обучения.

## 7. Пробелы относительно современного AI/ML engineer и researcher

| Ось | Что видно в плане | Что требует benchmark | Оценка |
|---|---|---|---|
| Математика и алгоритмы ML | В двухгодичном мосте есть только явно названная discrete mathematics; одногодичный маршрут опирается на предыдущий CS-бакалавриат | Probability/statistics, linear algebra, calculus/optimization, алгоритмическое понимание методов | **Слабое покрытие** |
| Classical ML и DL | В мостовом году есть общий AI 6 ECTS; в специализирующем году обязательного ML/DL-курса нет | Supervised/unsupervised/RL, generalization, metrics, optimization, neural/deep learning, transformers | **Крупный пробел** |
| Данные и эксперимент | Databases/DB integration и небольшой project practicum; нет явно названных data science, experimental design, reproducibility | Реальные датасеты, baselines, train/validation/test, error analysis, ablations, reproducible experiments | **Крупный пробел** |
| Production ML / MLOps | В плане 2025/26 есть generic containers/server architecture, но не ML lifecycle; в 2026/27 специализирующий software block убран | Tracking, registry, lineage, pipelines, CI/CD/CT, serving, drift/skew, monitoring, retraining | **Частичный общий фундамент, но ML-specific пробел** |
| GenAI/LLM | Нет обязательных названных курсов | Foundation models, transformers, RAG, fine-tuning, evaluation, guardrails, observability | **Пробел** |
| Responsible AI, privacy, security | В обязательных названиях и заявленных outcomes не видны | Bias/fairness, privacy, explainability, impact/risk assessment, security/governance | **Пробел** |
| Research preparation | Возможна thesis; нет явно названного курса research methods | Literature review, research question, methodology, statistical validity, reproducibility, publication/dissemination | **Частично** |
| Symbolic/agent AI | Agents, ontologies, intelligent architectures; с 2026/27 BDI/reactive/multi-agent focus | CS2023 сохраняет KRR, logic, planning и agents как значимые области | **Сильное нишевое покрытие** |

### Почему отсутствие ML в названиях особенно существенно

CS2023 — бакалаврский ориентир — уже требует neural networks, generative models, корректной оценки и societal impact. Если магистерская специализация в AI не показывает эти темы в обязательной части, нельзя автоматически предполагать, что выпускник получит современную ML-компетентность. Электив может закрыть отдельный пробел, но два неопределённых elective slots не создают гарантированный ML-track.

### Почему software architecture не равна MLOps

Containers, server apps и databases полезны, но production ML добавляет специфический жизненный цикл: dataset/model versioning, feature and training pipelines, experiment tracking, model registry, offline/online evaluation, training-serving skew, data/concept drift, retraining policy и мониторинг model quality. В опубликованном плане эти результаты не зафиксированы.

### Почему возможность PhD ещё не равна research preparation

Официальный профиль говорит, что выпускник может продолжить в докторантуре. Это юридически и академически правдоподобный outcome степени. Но учебный план не показывает обязательной подготовки по research methods, статистической валидности, воспроизводимости или публикации; государственный экзамен можно выбрать вместо thesis. Поэтому готовность к сильной research-oriented PhD будет сильно зависеть от индивидуальной темы, руководителя и самостоятельной работы.

## 8. Практическая рекомендация кандидату

### Программа подходит, если

- вам действительно интересны ontologies, semantic web, knowledge representation, BDI/reactive/multi-agent systems;
- вы хотите совмещать обучение с работой;
- у вас уже есть сильные математика и ML/DL, либо вы готовы параллельно закрыть их самостоятельно;
- вы заранее нашли руководителя и планируете дипломный проект, который добавит реальные данные, измеримые baselines и воспроизводимые эксперименты.

### Программа не выглядит достаточной сама по себе, если

- ваша цель — ML engineer в команде, которая обучает и продакшенизирует модели;
- вы хотите заниматься deep learning, NLP/CV, LLM/RAG или foundation models;
- вам нужна сильная математическая и исследовательская подготовка к competitive ML PhD;
- вы ожидаете, что слово «AI» в названии гарантирует Python/PyTorch, datasets, model evaluation и MLOps.

### Что придётся добавить самостоятельно

1. Линейная алгебра, multivariable calculus, вероятность, статистика, оптимизация.
2. Classical ML: supervised/unsupervised learning, model selection, uncertainty и evaluation.
3. Deep learning: PyTorch/JAX, CNN, sequence models, transformers, representation learning.
4. Один applied track: NLP/LLM, CV, RL или recommender systems.
5. Reproducible ML engineering: data/version control, experiment tracking, pipelines, serving и monitoring.
6. Responsible AI: privacy, bias/fairness, explainability, safety, governance и security.
7. Research practice: чтение статей, постановка вопроса, baselines/ablations, статистическая проверка, открытый reproducible artifact.

## 9. Вопросы координатору до подачи документов

1. Можно ли получить актуальные подробные syllabi и weekly topics всех AI-дисциплин набора 2026/27?
2. Что именно входит в «Теоретични основи на системи с изкуствен интелект»: probability/statistics, ML theory и optimization или преимущественно logic/agent theory?
3. Каков точный список Elective 1 и 2, какие из них гарантированно запускаются и доступны студентам этой программы? Есть ли ML, neural networks, deep learning, data mining, NLP/LLM или computer vision?
4. Какие языки и frameworks используются: Python, scikit-learn, PyTorch/JAX/TensorFlow, Java/JADE, Prolog, RDF/OWL/SPARQL?
5. Есть ли проекты на реальных датасетах с baseline comparison, train/validation/test, metrics, error analysis и reproducibility?
6. Есть ли ML deployment: API serving, model registry, CI/CD/CT, monitoring и drift detection?
7. Какова доля студентов, выбирающих thesis, какие темы и публикации были за последние 2–3 года?
8. Есть ли GPU/compute infrastructure, research labs, оплачиваемые стажировки и индустриальные партнёры именно по ML/GenAI?
9. Можно ли выбрать дипломную тему по ML/LLM, если обязательное ядро ориентировано на BDI/reactive/multi-agent systems?
10. Какой учебный план юридически применяется к конкретному набору: связанный 2025/26 или новый 2026/27?

## Итог

Это **не плохая программа вообще; это узкая программа, название которой легко прочитать шире, чем её фактическое ядро**. Её сильная сторона — связка software systems + symbolic/agent/ontology AI. Её слабая сторона — отсутствие доказуемого обязательного современного ML/DL/data/experimentation/MLOps/responsible-AI ядра.

Если цель — классические интеллектуальные и многоагентные системы, программа заслуживает рассмотрения после проверки syllabi и элективов. Если цель — современный ML engineer, GenAI engineer или ML researcher, выбирать её стоит только вместе с заранее спланированным внешним ML-треком, сильным thesis и реальным production/research опытом.
