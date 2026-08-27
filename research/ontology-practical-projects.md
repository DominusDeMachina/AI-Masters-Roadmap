# Практическое применение онтологий: семь открытых проектов

Дата проверки источников: 27 августа 2026 года.

## Короткий ответ

На практике онтология редко является самостоятельным приложением. Обычно это общий, машиночитаемый договор о предметной области:

- **классы** отвечают на вопрос «какие типы сущностей существуют?»;
- **свойства/отношения** — «как они могут быть связаны?»;
- **аксиомы** — «что из чего следует?» (`A` — подкласс `B`, свойства обратны, классы несовместимы, есть ограничения на значения и количество связей);
- **экземпляры и утверждения** образуют конкретный граф знаний;
- **reasoner** проверяет логическую непротиворечивость и выводит неявные типы/отношения;
- **SPARQL, поиск, аналитика или GraphRAG** используют получившийся граф.

В терминах OWL объект называется individual, категория — class, отношение — property. OWL специально предназначен не только для записи, но и для логического вывода и проверки согласованности знаний ([W3C OWL 2 Primer](https://www.w3.org/TR/owl2-primer/)). Важно: OWL обычно работает в предположении открытого мира. Поэтому `domain`/`range` и многие OWL-ограничения — это прежде всего семантика для вывода, а не запреты загрузки данных как в SQL. Для строгой проверки записей часто добавляют [SHACL](https://www.w3.org/TR/shacl/), ShEx или прикладную валидацию.

## Быстрое сравнение

| Проект | Где применяется | Формальность | Самый короткий эксперимент |
|---|---|---|---|
| Protégé + Pizza | обучение и проектирование OWL | строгая OWL-модель | открыть Pizza и запустить HermiT |
| Schema.org | разметка веб-страниц для поисковиков | мягкий словарь/схема | проверить JSON-LD в Validator |
| Gene Ontology | биоинформатика и анализ функций генов | формальная онтология + аннотации | найти термин в AmiGO, сделать enrichment |
| DBpedia Ontology | интеграция фактов Wikipedia и Linked Data | OWL/RDFS-схема над большим графом | выполнить SPARQL-запрос |
| Wikidata | общий многоязычный граф знаний | распределённая, частично формализованная модель | выполнить запрос в WDQS |
| SOSA/SSN | IoT, датчики и научные наблюдения | лёгкое ядро + более строгая OWL-надстройка | описать одно наблюдение в Turtle |
| CIDOC CRM | музеи, архивы, provenance | формальная событийная модель | описать создание одного экспоната |

## 1. Protégé и Pizza: учебный полигон полного цикла

**Задача.** [Protégé Desktop](https://github.com/protegeproject/protege) — бесплатный open-source редактор OWL-онтологий. Pizza — намеренно знакомая предметная область, достаточно простая для новичка и достаточно богатая, чтобы показать классы, свойства, ограничения и автоматическую классификацию ([официальное объяснение примера](https://protegewiki.stanford.edu/wiki/Pr4_UG_ex_Pizza)).

**Что находится в модели.** Классы: `Pizza`, `PizzaBase`, `PizzaTopping`, `Margherita`, `VegetarianPizza`, виды основы и начинок. Свойства: `hasTopping`, `hasBase`. Аксиомы и ограничения, например:

```text
Margherita SubClassOf
  hasTopping some MozzarellaTopping,
  hasTopping some TomatoTopping,
  hasTopping only (MozzarellaTopping or TomatoTopping)

VegetarianPizza EquivalentTo
  Pizza and not (hasTopping some (MeatTopping or FishTopping))
```

Тут видны экзистенциальное ограничение `some`, замыкающее `only`, эквивалентное определение класса, непересекающиеся классы и cardinality-ограничения. Пошагово они строятся в официальном руководстве [Pizzas in 10 Minutes](https://protegewiki.stanford.edu/wiki/Protege4Pizzas10Minutes).

**Как попробовать.** Установить Protégé, выбрать `File → Open from URL`, вставить `http://protege.stanford.edu/ontologies/pizza/pizza.owl`, открыть `Entities`, затем `Reasoner → HermiT` и запустить классификацию. Документация показывает, как сравнить asserted и inferred hierarchy и воспользоваться `DL Query` ([Getting Started](https://protegeproject.github.io/protege/getting-started/)).

**Доступность.** Код Protégé опубликован под BSD 2-Clause ([репозиторий и лицензия](https://github.com/protegeproject/protege/blob/master/license.txt)); Pizza доступна по публичному URL из документации.

## 2. Schema.org: общий язык разметки веб-страниц

**Задача.** [Schema.org](https://schema.org/docs/gs.html) помогает сайтам одинаково обозначать людей, организации, товары, события, вакансии, рецепты и другие объекты. Поисковик или другой потребитель получает не просто текст, а структурированные данные, обычно в JSON-LD, RDFa или Microdata.

**Что находится в модели.** Классы: [`Person`](https://schema.org/Person), [`Organization`](https://schema.org/Organization), `Product`, `Event`. Например, [`worksFor`](https://schema.org/worksFor) связывает `Person` с `Organization`. Типы образуют иерархию, а свойства описаны через `domainIncludes` и `rangeIncludes` ([модель данных](https://schema.org/docs/datamodel.html)). Это намеренно **мягкая** схема: обязательных полей нет, а domain/range — рекомендации, «closer to guidelines than to formal rules» ([как развивается Schema.org](https://schema.org/docs/howwework.html)).

```json
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "Иван Иванов",
  "worksFor": { "@type": "Organization", "name": "Acme" }
}
```

**Как попробовать.** Вставить этот JSON-LD в [Schema Markup Validator](https://validator.schema.org/), затем открыть [иерархию типов](https://schema.org/docs/full.html). Машиночитаемые версии словаря доступны на [странице разработчиков](https://schema.org/docs/developers.html).

**Доступность.** Словарь опубликован по CC BY-SA 3.0 ([условия](https://schema.org/docs/terms.html)). Экспериментальное OWL-представление существует, но проект предупреждает, что это приближение, а не нормативное определение Schema.org.

## 3. Gene Ontology: единый язык функций генов

**Задача.** Gene Ontology (GO) позволяет одинаково аннотировать функции генов и их продуктов у разных организмов. Практический сценарий: после эксперимента взять список изменивших активность генов и выяснить, какие биологические процессы или клеточные компоненты в нём статистически представлены сильнее.

**Что находится в модели.** Три верхних раздела: `Molecular Function`, `Biological Process`, `Cellular Component`. Конкретные классы: например, `glucose transport`, `monosaccharide transport`, `mitochondrial membrane`. Связи: `is_a`, `part_of`, `regulates`, `positively_regulates`, `negatively_regulates`. Аксиомы позволяют выводить более общие функции и композиции отношений; например, `is_a ∘ part_of → part_of` ([отношения и правила вывода GO](https://geneontology.org/docs/ontology-relations/)). Важно: сами гены обычно не являются классами GO — отдельные аннотации связывают ген/генный продукт с онтологическим термином.

**Как попробовать.** Найти `mitochondrion` или GO ID в [AmiGO](https://amigo.geneontology.org/amigo), посмотреть родителей, потомков и связанные гены; затем вставить список gene IDs в [GO Enrichment Analysis](https://geneontology.org/docs/go-enrichment-analysis/). Для локальной работы можно скачать `go-basic.obo`, `go-basic.owl` или JSON; `go-basic` сделан ациклическим для совместимости с большинством аналитических инструментов ([скачивание](https://geneontology.org/docs/download-ontology/)).

**Доступность.** Онтология и продукты GO распространяются по CC BY 4.0; GO просит цитировать проект и указывать релиз ([citation policy](https://geneontology.org/docs/go-citation-policy/)).

## 4. DBpedia Ontology: общая схема над фактами Wikipedia

**Задача.** DBpedia извлекает данные из неодинаковых Wikipedia-инфобоксов и приводит их к общей междоменной онтологии. Благодаря этому один SPARQL-запрос может связать людей, места, компании, программные продукты и произведения ([обзор проекта](https://www.dbpedia.org/about/), [ресурс об онтологии](https://www.dbpedia.org/resources/ontology/)).

**Что находится в модели.** Классы: `dbo:Person`, `dbo:Place`, `dbo:Scientist`, `dbo:Software`. Свойство `dbo:doctoralAdvisor` связывает `Scientist` с `Person`; `dbo:birthPlace` — объектное свойство с range `Place`. Используются `rdfs:subClassOf`, `rdfs:domain`, `rdfs:range`, `owl:equivalentClass` и `owl:equivalentProperty`, в том числе сопоставления со Schema.org и Wikidata ([как устроена и редактируется онтология](https://mappings.dbpedia.org/index.php/How_to_edit_the_DBpedia_Ontology), [`dbo:Person`](https://dbpedia.org/ontology/Person), [`dbo:birthPlace`](https://dbpedia.org/ontology/birthPlace)).

**Как попробовать.** Открыть [публичный endpoint](https://dbpedia.org/sparql) и выполнить:

```sparql
PREFIX dbo:  <http://dbpedia.org/ontology/>
PREFIX dbr:  <http://dbpedia.org/resource/>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?place ?label WHERE {
  dbr:Marie_Curie dbo:birthPlace ?place .
  OPTIONAL { ?place rdfs:label ?label . FILTER(lang(?label) = "en") }
}
```

Есть Linked Data-страницы для URI, RDF-дампы и [документация по SPARQL-доступу](https://www.dbpedia.org/resources/sparql/).

**Доступность.** Метаданные онтологии указывают CC BY-SA 3.0 ([ontology URI](https://dbpedia.org/ontology/)); DBpedia описывает двойное лицензирование извлечённых данных CC BY-SA 3.0 / GNU FDL ([imprint](https://www.dbpedia.org/imprint/)). Публичный endpoint бесплатен, но рассчитан на fair use.

## 5. Wikidata: граф знаний с «лёгкой» распределённой онтологией

**Задача.** Wikidata — общее многоязычное хранилище структурированных данных для Wikipedia, Wikimedia Commons и внешних приложений: дат, координат, внешних идентификаторов, биографических и научных фактов ([введение](https://www.wikidata.org/wiki/Help:Introduction)).

**Что напоминает онтологию.** Items имеют ID `Q…`, Properties — `P…`; у свойства задан тип значения. `instance of (P31)` выполняет роль принадлежности классу, `subclass of (P279)` — иерархии классов ([основные отношения принадлежности](https://www.wikidata.org/wiki/Help:Basic_membership_properties)). У утверждения могут быть qualifiers, references и rank ([Wikibase Data Model](https://www.mediawiki.org/wiki/Wikibase/DataModel)). Ограничения свойств проверяют типы, уникальность, формат и допустимые квалификаторы ([портал constraints](https://www.wikidata.org/wiki/Help:Property_constraints_portal)); отдельные области можно формализовать и проверять через [EntitySchema/ShEx](https://www.mediawiki.org/wiki/Extension:EntitySchema).

**Почему это не одна строгая формальная онтология.** Wikibase задаёт универсальную метамодель утверждений, но предметные классы и правила создаёт сообщество. Граф допускает несколько расходящихся утверждений с источниками и рангами. Property constraints обычно сообщают о нарушениях, но не запрещают записать данные ([WikibaseQualityConstraints](https://www.mediawiki.org/wiki/Extension:WikibaseQualityConstraints)); ShEx-схемы покрывают только выбранные подмножества. Поэтому точнее называть Wikidata графом знаний с распределённой, частично формализованной онтологией, а не единой исполняемой OWL-схемой.

**Как попробовать.** Открыть [Wikidata Query Service](https://query.wikidata.org/) и выполнить:

```sparql
SELECT ?occupation ?occupationLabel WHERE {
  wd:Q7186 wdt:P106 ?occupation .
  SERVICE wikibase:label { bd:serviceParam wikibase:language "ru,en". }
}
```

JSON/RDF одного объекта доступен напрямую, например [`Q42.json`](https://www.wikidata.org/wiki/Special:EntityData/Q42.json); остальные способы перечислены в [Data access](https://www.wikidata.org/wiki/Help:Data_access).

**Доступность.** Структурированные данные опубликованы по CC0; тексты остальных пространств — CC BY-SA 4.0 ([лицензирование](https://www.wikidata.org/wiki/Wikidata:Licensing)).

## 6. SOSA/SSN: общий язык датчиков и наблюдений

**Задача.** Стандарт W3C/OGC помогает одинаково описывать показания метеостанций, спутников, смартфонов и промышленных датчиков: что наблюдали, каким сенсором и методом, у какого объекта, когда и с каким результатом ([стабильная спецификация и примеры](https://www.w3.org/TR/vocab-ssn/)).

**Что находится в модели.** Классы: `Sensor`, `Observation`, `FeatureOfInterest`, `ObservableProperty`, `Result`, `Procedure`, `Platform`. Свойства: `madeBySensor`, `observedProperty`, `hasFeatureOfInterest`, `hasResult`, `resultTime`, `hosts`.

```text
Observation-147
  madeBySensor          -> WindSensor-14
  observedProperty      -> WindSpeed
  hasFeatureOfInterest  -> Location-4687
  hasSimpleResult       -> "47 km/h"
```

Лёгкая SOSA намеренно содержит минимум обязательной семантики. Полная SSN добавляет OWL-аксиомы: cardinality-ограничения для наблюдения, range `Sensor` для `madeBySensor`, обратность `madeObservation`/`madeBySensor` и другие правила.

**Как попробовать.** Открыть в спецификации примеры `Wind sensor spinning cups` или `Tree height measurement`, скачать [RDF SOSA](https://www.w3.org/ns/sosa/) и [RDF SSN](https://www.w3.org/ns/ssn/), открыть их в Protégé или загрузить в RDF-store. Затем создать несколько наблюдений в Turtle и запросить `?observation sosa:hasSimpleResult ?value`.

**Доступность.** Версия 2017 года — W3C Recommendation; [2023 Edition](https://www.w3.org/TR/vocab-ssn-2023/) на дату проверки остаётся рабочим черновиком. RDF-файлы указывают W3C Software and Document License и OGC Software License; исходники находятся в [репозитории W3C](https://github.com/w3c/sdw-sosa-ssn).

## 7. CIDOC CRM: события и provenance для музеев и архивов

**Задача.** CIDOC CRM служит семантическим «клеем» для музейных, архивных и библиотечных каталогов. Вместо плоского поля «автор» создание объекта моделируется отдельным событием: кто участвовал, что было произведено, где и когда. Это облегчает интеграцию разных каталогов и сохраняет происхождение сведений ([официальный сайт](https://cidoc-crm.org/)).

**Что находится в модели.** Классы: `E21 Person`, `E39 Actor`, `E22 Human-Made Object`, `E12 Production`, `E52 Time-Span`, `E53 Place`. Свойства: `P108 has produced`, `P14 carried out by`, `P4 has time-span`, `P7 took place at`.

```text
Создание картины (E12 Production)
  P108 has produced  -> Картина (E22 Human-Made Object)
  P14 carried out by -> Художник (E21 Person)
  P4 has time-span   -> Период создания (E52 Time-Span)
```

Аксиомы задают иерархии и выводы: `E12 Production` — подкласс и `E11 Modification`, и `E63 Beginning of Existence`; `P108` имеет domain `E12` и range `E24 Physical Human-Made Thing`; `P14` — подотношение `P11 had participant`. Квантификации задают ожидаемую обязательность/множественность связей ([интерактивный справочник 7.1.3](https://cidoc-crm.org/html/cidoc_crm_v7.1.3.html)).

**Как попробовать.** Открыть в справочнике `E12`, `P108` и `P14`, скачать официальный [RDFS 7.1.3](https://cidoc-crm.org/rdfs/7.1.3/CIDOC_CRM_v7.1.3.rdfs) и загрузить в Protégé. Затем описать один экспонат отдельными узлами объекта, события производства, автора, места и времени.

**Доступность.** Последний официальный релиз — 7.1.3; более новые версии на странице проекта обозначены как draft ([страница релиза](https://cidoc-crm.org/get-last-official-release)). Спецификация 7.1.3 опубликована по CC BY 4.0 ([официальный PDF](https://cidoc-crm.org/sites/default/files/cidoc_crm_version_7.1.3.pdf)).

## Как это применить в собственном GraphRAG-проекте

Минимальная полезная архитектура выглядит так:

```text
документы/API
  -> извлечение сущностей и фактов по разрешённым классам/отношениям
  -> нормализация идентификаторов и provenance
  -> граф фактов
  -> reasoner и/или SHACL-проверка
  -> SPARQL/graph traversal + vector retrieval
  -> контекст для LLM с источниками
```

Практический эффект онтологии здесь не в «красивой диаграмме», а в пяти вещах:

1. LLM извлекает факты в ограниченный набор типов, а не придумывает новый label для каждого документа.
2. Разные источники сопоставляются с одинаковыми сущностями и отношениями.
3. Можно детерминированно вывести дополнительные типы и связи до вызова LLM.
4. Запросы и доступы строятся по семантике (`WriteAction`, `requiresApproval`, `belongsToTenant`), а не по случайным строкам.
5. GraphRAG получает предсказуемые графовые переходы и объяснимый provenance.

Для небольшого Operations Copilot достаточно начать с 8–15 классов (`Tenant`, `User`, `Document`, `Workflow`, `Tool`, `Action`, `Permission`, `Evidence`), 10–20 свойств (`belongsToTenant`, `derivedFrom`, `requiresPermission`, `requiresApproval`, `producesEvidence`) и нескольких проверяемых правил. Например:

```text
WriteAction SubClassOf requiresApproval some Approval
Evidence SubClassOf derivedFrom some Source
```

После этого нужны не тысячи классов, а competency questions — конкретные вопросы, на которые модель должна отвечать: «какие действия могут изменить внешнюю систему?», «какое подтверждение разрешает этот вызов?», «из какого источника получен факт?», «принадлежит ли документ тому же tenant?». Если на них нельзя ответить SPARQL-запросом или детерминированным правилом, онтология пока не помогает приложению.

## Рекомендуемый порядок знакомства

1. **Protégé/Pizza** — увидеть разницу между утверждённым и выведенным знанием.
2. **Schema.org Validator** — понять ценность общего словаря без сложной логики.
3. **Wikidata Query Service и DBpedia SPARQL** — почувствовать разницу между схемой и большим графом экземпляров.
4. **GO или SOSA/SSN** — разобрать один зрелый отраслевой стандарт.
5. Создать маленькую онтологию под 5–10 competency questions своего проекта; только затем подключать её к extraction и GraphRAG.
