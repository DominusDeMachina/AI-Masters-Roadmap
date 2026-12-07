#!/usr/bin/env python3
"""Build a polished Russian-language PDF checklist for FMI Plovdiv admission."""

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Flowable,
    Frame,
    HRFlowable,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "checklist-dokumentov-postuplenie-fmi-pu-2026-2027.pdf"

FONT_REGULAR = Path("/System/Library/Fonts/Supplemental/Arial.ttf")
FONT_BOLD = Path("/System/Library/Fonts/Supplemental/Arial Bold.ttf")
FONT_ITALIC = Path("/System/Library/Fonts/Supplemental/Arial Italic.ttf")

NAVY = colors.HexColor("#16233B")
INDIGO = colors.HexColor("#4255D4")
TEAL = colors.HexColor("#0D9488")
SKY = colors.HexColor("#EAF3FF")
MINT = colors.HexColor("#EAF8F4")
AMBER_BG = colors.HexColor("#FFF5DB")
AMBER = colors.HexColor("#A35F00")
PAPER = colors.HexColor("#F7F9FC")
INK = colors.HexColor("#24324A")
MUTED = colors.HexColor("#64748B")
LINE = colors.HexColor("#DCE3EE")
WHITE = colors.white


def register_fonts() -> None:
    for path in (FONT_REGULAR, FONT_BOLD, FONT_ITALIC):
        if not path.exists():
            raise FileNotFoundError(f"Required font not found: {path}")
    pdfmetrics.registerFont(TTFont("ArialChecklist", str(FONT_REGULAR)))
    pdfmetrics.registerFont(TTFont("ArialChecklist-Bold", str(FONT_BOLD)))
    pdfmetrics.registerFont(TTFont("ArialChecklist-Italic", str(FONT_ITALIC)))
    pdfmetrics.registerFontFamily(
        "ArialChecklist",
        normal="ArialChecklist",
        bold="ArialChecklist-Bold",
        italic="ArialChecklist-Italic",
    )


class Checkbox(Flowable):
    def __init__(self, size: float = 10, stroke=INDIGO):
        super().__init__()
        self.size = size
        self.stroke = stroke
        self.width = size
        self.height = size

    def draw(self) -> None:
        self.canv.setStrokeColor(self.stroke)
        self.canv.setLineWidth(1.2)
        self.canv.roundRect(0, 0, self.size, self.size, 1.8, stroke=1, fill=0)


class StatusDots(Flowable):
    """Three small status boxes: prepared, copy, packed."""

    def __init__(self, size: float = 8, gap: float = 5):
        super().__init__()
        self.size = size
        self.gap = gap
        self.width = size * 3 + gap * 2
        self.height = size

    def draw(self) -> None:
        self.canv.setStrokeColor(TEAL)
        self.canv.setLineWidth(0.9)
        for i in range(3):
            x = i * (self.size + self.gap)
            self.canv.rect(x, 0, self.size, self.size, stroke=1, fill=0)


def p(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(text, style)


def checklist_table(items, styles, conditional: bool = False) -> Table:
    rows = []
    for title, detail in items:
        title_color = NAVY if not conditional else AMBER
        body = (
            f'<font color="{title_color.hexval()}"><b>{escape(title)}</b></font><br/>'
            f'<font color="{MUTED.hexval()}">{escape(detail)}</font>'
        )
        rows.append([Checkbox(stroke=AMBER if conditional else INDIGO), p(body, styles["check"]), StatusDots()])
    table = Table(rows, colWidths=[8 * mm, 139 * mm, 23 * mm], hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("LINEBELOW", (1, 0), (-1, -2), 0.5, LINE),
            ]
        )
    )
    return table


def section_header(number: str, title: str, styles, color=INDIGO) -> Table:
    badge = Table([[p(f"<b>{escape(number)}</b>", styles["badge_text"])]], colWidths=[10 * mm], rowHeights=[10 * mm])
    badge.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), color),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("BOX", (0, 0), (-1, -1), 0, color),
            ]
        )
    )
    return Table(
        [[badge, p(escape(title), styles["section"])]],
        colWidths=[14 * mm, 156 * mm],
        style=TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]
        ),
        hAlign="LEFT",
    )


def info_card(label: str, value: str, styles, bg=SKY, accent=INDIGO) -> Table:
    label_p = p(f'<font color="{accent.hexval()}"><b>{escape(label.upper())}</b></font>', styles["card_label"])
    value_p = p(value, styles["card_value"])
    table = Table([[label_p], [value_p]], colWidths=[82 * mm])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), bg),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.Color(accent.red, accent.green, accent.blue, alpha=0.15)),
                ("LEFTPADDING", (0, 0), (-1, -1), 6 * mm),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6 * mm),
                ("TOPPADDING", (0, 0), (-1, 0), 4 * mm),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 1.5 * mm),
                ("TOPPADDING", (0, 1), (-1, 1), 0),
                ("BOTTOMPADDING", (0, 1), (-1, 1), 4 * mm),
            ]
        )
    )
    return table


def source_paragraph(title: str, url: str, styles) -> Paragraph:
    return p(
        f'<link href="{url}" color="{INDIGO.hexval()}"><u>{escape(title)}</u></link><br/>'
        f'<font color="{MUTED.hexval()}" size="7.5">{escape(url)}</font>',
        styles["source"],
    )


def build_styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "Title",
            parent=base["Title"],
            fontName="ArialChecklist-Bold",
            fontSize=25,
            leading=28,
            textColor=WHITE,
            alignment=TA_LEFT,
            spaceAfter=0,
        ),
        "subtitle": ParagraphStyle(
            "Subtitle",
            parent=base["Normal"],
            fontName="ArialChecklist",
            fontSize=10.5,
            leading=14,
            textColor=colors.HexColor("#DCE6FF"),
        ),
        "eyebrow": ParagraphStyle(
            "Eyebrow",
            parent=base["Normal"],
            fontName="ArialChecklist-Bold",
            fontSize=8,
            leading=10,
            textColor=colors.HexColor("#A7F3D0"),
            tracking=0.8,
        ),
        "section": ParagraphStyle(
            "Section",
            parent=base["Heading2"],
            fontName="ArialChecklist-Bold",
            fontSize=14,
            leading=17,
            textColor=NAVY,
            spaceAfter=0,
        ),
        "badge_text": ParagraphStyle(
            "BadgeText",
            parent=base["Normal"],
            fontName="ArialChecklist-Bold",
            fontSize=11,
            leading=11,
            textColor=WHITE,
            alignment=TA_CENTER,
        ),
        "body": ParagraphStyle(
            "Body",
            parent=base["Normal"],
            fontName="ArialChecklist",
            fontSize=9.2,
            leading=12.4,
            textColor=INK,
        ),
        "small": ParagraphStyle(
            "Small",
            parent=base["Normal"],
            fontName="ArialChecklist",
            fontSize=8.2,
            leading=10.8,
            textColor=MUTED,
        ),
        "check": ParagraphStyle(
            "Check",
            parent=base["Normal"],
            fontName="ArialChecklist",
            fontSize=9,
            leading=11.5,
            textColor=INK,
        ),
        "card_label": ParagraphStyle(
            "CardLabel",
            parent=base["Normal"],
            fontName="ArialChecklist-Bold",
            fontSize=7.2,
            leading=9,
            tracking=0.4,
        ),
        "card_value": ParagraphStyle(
            "CardValue",
            parent=base["Normal"],
            fontName="ArialChecklist-Bold",
            fontSize=10,
            leading=13,
            textColor=NAVY,
        ),
        "note": ParagraphStyle(
            "Note",
            parent=base["Normal"],
            fontName="ArialChecklist",
            fontSize=8.5,
            leading=11.2,
            textColor=INK,
        ),
        "source": ParagraphStyle(
            "Source",
            parent=base["Normal"],
            fontName="ArialChecklist",
            fontSize=8.2,
            leading=10.2,
            textColor=INK,
            spaceAfter=6,
        ),
        "footer": ParagraphStyle(
            "Footer",
            parent=base["Normal"],
            fontName="ArialChecklist",
            fontSize=7.5,
            leading=9,
            textColor=MUTED,
        ),
    }


def on_page(canvas, doc):
    width, _ = A4
    canvas.saveState()
    canvas.setStrokeColor(LINE)
    canvas.setLineWidth(0.5)
    canvas.line(20 * mm, 14 * mm, width - 20 * mm, 14 * mm)
    canvas.setFillColor(MUTED)
    canvas.setFont("ArialChecklist", 7.5)
    canvas.drawString(20 * mm, 9.4 * mm, "Личный рабочий чеклист · Проверено 3 сентября 2026")
    canvas.drawRightString(width - 20 * mm, 9.4 * mm, f"{doc.page}")
    canvas.restoreState()


def build_pdf() -> Path:
    register_fonts()
    styles = build_styles()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    doc = BaseDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
        topMargin=16 * mm,
        bottomMargin=19 * mm,
        title="Чеклист документов для поступления в магистратуру ФМИ ПУ 2026/27",
        author="AI-Masters-Roadmap",
        subject="Поступление в магистратуру ФМИ Пловдивского университета",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="checklist", frames=[frame], onPage=on_page)])

    story = []

    hero = Table(
        [[
            p("МАГИСТРАТУРА · ФМИ ПУ · 2026/27", styles["eyebrow"]),
        ], [
            p("Чеклист документов", styles["title"]),
        ], [
            p(
                "«Софтуерни технологии за системи с изкуствен интелект»<br/>"
                "1 год / 2 семестра · очная форма · платное обучение",
                styles["subtitle"],
            )
        ]],
        colWidths=[170 * mm],
    )
    hero.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), NAVY),
                ("LEFTPADDING", (0, 0), (-1, -1), 9 * mm),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9 * mm),
                ("TOPPADDING", (0, 0), (-1, 0), 6 * mm),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 2 * mm),
                ("TOPPADDING", (0, 1), (-1, 1), 0),
                ("BOTTOMPADDING", (0, 1), (-1, 1), 3 * mm),
                ("TOPPADDING", (0, 2), (-1, 2), 0),
                ("BOTTOMPADDING", (0, 2), (-1, 2), 7 * mm),
            ]
        )
    )
    story += [hero, Spacer(1, 5 * mm)]

    cards = Table(
        [[
            info_card("Подача", "10 сентября - 2 октября 2026<br/><font size='8'>рабочие дни · 10:00-12:30 / 13:30-15:30</font>", styles),
            info_card("Куда идти", "Новый корпус ПУ · кабинеты 337, 339, 340<br/><font size='8'>бул. „България“ №236</font>", styles, bg=MINT, accent=TEAL),
        ]],
        colWidths=[84 * mm, 84 * mm],
        hAlign="LEFT",
    )
    cards.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 2 * mm)]))
    meta_row = Table(
        [[
            p("Телефоны ФМИ: 032/261-736 · 032/261-755 · 032/261-788", styles["small"]),
            p("Статус справа: готово · копия · вложено", styles["small"]),
        ]],
        colWidths=[100 * mm, 70 * mm],
    )
    meta_row.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("ALIGN", (1, 0), (1, 0), "RIGHT")]))
    story += [cards, Spacer(1, 2 * mm), meta_row, Spacer(1, 4 * mm)]

    story += [section_header("1", "Обязательный пакет для подачи", styles), Spacer(1, 2.5 * mm)]
    submission_items = [
        (
            "Заявление до декана ФМИ",
            "Заполнить по образцу факультета. Проверь написание ФИО, название программы и выбранную продолжительность обучения.",
        ),
        (
            "Диплом о высшем образовании: оригинал + 1 копия",
            "Оригинал нужен для сверки и должен быть сразу возвращён. Копия остаётся в пакете.",
        ),
        (
            "Если диплом ещё не выдан: оригинал уверения о дипломировании",
            "В уверении должны быть указаны средний балл за обучение и результат государственных экзаменов / защиты.",
        ),
        (
            "Документ об оплате кандидатской таксы — 25 €",
            "Распечатать квитанцию / платёжное поручение. Оплаченная такса при отказе не возвращается.",
        ),
        (
            "Документ, удостоверяющий личность",
            "Только предъявить при подаче. Ксерокопия по общим правилам не требуется.",
        ),
    ]
    story += [checklist_table(submission_items, styles), Spacer(1, 3 * mm)]

    note = Table(
        [[p(
            f'<font color="{AMBER.hexval()}"><b>Безопасный вариант:</b></font> хотя страница ФМИ кратко указывает «копия диплома или уверение», '
            "общие правила ПУ требуют оригинал и копию. Возьми оба документа.",
            styles["note"],
        )]],
        colWidths=[170 * mm],
    )
    note.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), AMBER_BG),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#F2D18B")),
                ("LEFTPADDING", (0, 0), (-1, -1), 5 * mm),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5 * mm),
                ("TOPPADDING", (0, 0), (-1, -1), 3.5 * mm),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5 * mm),
            ]
        )
    )
    story += [note, Spacer(1, 4 * mm)]

    story += [section_header("2", "Если применимо к твоей ситуации", styles, color=AMBER), Spacer(1, 2 * mm)]
    conditional_items = [
        (
            "Документ-основание для освобождения от кандидатской таксы",
            "Например, при инвалидности 70%+, статусе круглого сироты до 26 лет или иной категории из правил ПУ.",
        ),
        (
            "Решение ПУ о признании зарубежного высшего образования",
            "Обязательно, если диплом получен в иностранном вузе; без завершённого признания к конкурсу не допускают.",
        ),
        (
            "Документ о владении болгарским языком",
            "Только для иностранных граждан, которые будут обучаться на болгарском языке.",
        ),
    ]
    story += [checklist_table(conditional_items, styles, conditional=True), Spacer(1, 3 * mm)]
    story += [p("Дата подачи: ____________________     Входящий №: ____________________", styles["small"]), PageBreak()]

    story += [p("ПОСЛЕ ПУБЛИКАЦИИ РЕЙТИНГА", styles["eyebrow"]), Spacer(1, 1 * mm)]
    story += [p('<font color="#16233B">Документы для зачисления</font>', ParagraphStyle("Page2Title", parent=styles["title"], textColor=NAVY, fontSize=23, leading=27)), Spacer(1, 2 * mm)]
    story += [p("Этот пакет понадобится только после публикации результатов и при условии зачисления.", styles["body"]), Spacer(1, 5 * mm)]

    timeline = Table(
        [[
            info_card("Результаты", "7 октября 2026", styles),
            info_card("Зачисление", "7-16 октября 2026", styles, bg=MINT, accent=TEAL),
        ]],
        colWidths=[84 * mm, 84 * mm],
    )
    timeline.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 2 * mm)]))
    story += [timeline, Spacer(1, 6 * mm)]

    story += [section_header("3", "Пакет для зачисления", styles), Spacer(1, 2.5 * mm)]
    enrollment_items = [
        (
            "Диплом о высшем образовании: оригинал + 1 копия",
            "Если зачисляешься по уверению, принеси его оригинал; диплом нужно донести сразу после получения.",
        ),
        (
            "Копия диплома о среднем образовании",
            "В общих правилах ПУ для зачисления требуется именно копия.",
        ),
        (
            "Документ, удостоверяющий личность",
            "Только предъявить; ксерокопия не требуется.",
        ),
        (
            "Документ об оплате семестровой таксы",
            "Оплатить по актуальным реквизитам и сумме ФМИ до зачисления; сохранить квитанцию.",
        ),
        (
            "3 фотографии 3,5 × 4,5 см",
            "Подготовить одинаковые актуальные фотографии.",
        ),
        (
            "Комплект документов для новопринятых студентов",
            "Купить в книжном магазине Ректората или Нового корпуса университета.",
        ),
        (
            "Документ о владении болгарским языком",
            "Только для иностранных граждан, обучающихся на болгарском языке.",
        ),
    ]
    story += [checklist_table(enrollment_items, styles), Spacer(1, 4 * mm)]

    enrollment_note = Table(
        [[p(
            '<b>Не пропусти срок.</b> По правилам ПУ принятый кандидат, который не зачислился вовремя, теряет право на место. '
            "При платном обучении может также потребоваться договор на обучение, который оформляется при зачислении.",
            styles["note"],
        )]],
        colWidths=[170 * mm],
    )
    enrollment_note.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), MINT),
                ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#B7E3D8")),
                ("LEFTPADDING", (0, 0), (-1, -1), 5 * mm),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5 * mm),
                ("TOPPADDING", (0, 0), (-1, -1), 3.5 * mm),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5 * mm),
            ]
        )
    )
    story += [enrollment_note, Spacer(1, 7 * mm)]

    story += [section_header("4", "Официальные источники", styles, color=TEAL), Spacer(1, 3 * mm)]
    sources = [
        (
            "Магистерские программы ПУ 2026/27 — сроки, кабинеты и перечень ФМИ",
            "https://uni-plovdiv.bg/pages/index/1311/",
        ),
        (
            "Правила приёма в магистратуру ПУ 2026/27 — пункты 10 и 22",
            "https://uni-plovdiv.bg/uploads/site/Mag26-27/pravila_2026.pdf",
        ),
        (
            "Описание программ ФМИ 2026/27 — условия выбранной программы",
            "https://uni-plovdiv.bg/uploads/site/Mag26-27/06_FMI_2026.pdf",
        ),
    ]
    for title, url in sources:
        story.append(source_paragraph(title, url, styles))

    story += [Spacer(1, 3 * mm), HRFlowable(width="100%", thickness=0.6, color=LINE), Spacer(1, 3 * mm)]
    story += [p(
        "Перед оплатой семестровой таксы и финальным визитом проверь свежие объявления ФМИ: суммы и организационные детали могут обновляться факультетом.",
        styles["small"],
    )]

    doc.build(story)
    return OUTPUT


if __name__ == "__main__":
    path = build_pdf()
    print(path)
