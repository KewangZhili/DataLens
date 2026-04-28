import os

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# ── Light Theme Colors ──
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BG = RGBColor(0xF5, 0xF5, 0xF7)
BLACK = RGBColor(0x1D, 0x1D, 0x1F)
GRAY_800 = RGBColor(0x1D, 0x1D, 0x1F)
GRAY_700 = RGBColor(0x42, 0x42, 0x45)
GRAY_600 = RGBColor(0x6E, 0x6E, 0x73)
GRAY_500 = RGBColor(0x86, 0x86, 0x8B)
GRAY_400 = RGBColor(0xAF, 0xAF, 0xB2)
GRAY_200 = RGBColor(0xE8, 0xE8, 0xED)
GRAY_100 = RGBColor(0xF5, 0xF5, 0xF7)
BLUE = RGBColor(0x00, 0x71, 0xE3)
BLUE_LIGHT = RGBColor(0xE8, 0xF0, 0xFE)
GREEN = RGBColor(0x1B, 0x8A, 0x2D)
GREEN_LIGHT = RGBColor(0xE6, 0xF4, 0xEA)
RED = RGBColor(0xD9, 0x30, 0x25)
ORANGE = RGBColor(0xE8, 0x71, 0x00)
ORANGE_LIGHT = RGBColor(0xFE, 0xF3, 0xE5)
PURPLE = RGBColor(0x8E, 0x3D, 0xC0)
PURPLE_LIGHT = RGBColor(0xF3, 0xE8, 0xFD)
TEAL = RGBColor(0x0E, 0x82, 0xA8)
TEAL_LIGHT = RGBColor(0xE1, 0xF5, 0xFE)
CARD_BG = RGBColor(0xFF, 0xFF, 0xFF)
CARD_BORDER = RGBColor(0xE0, 0xE0, 0xE3)
TABLE_HEADER = RGBColor(0x1D, 0x1D, 0x1F)
TABLE_EVEN = RGBColor(0xF8, 0xF8, 0xFA)
TABLE_ODD = WHITE
CODE_BG = RGBColor(0xF4, 0xF4, 0xF6)
CODE_TEXT = RGBColor(0x33, 0x33, 0x36)

def set_slide_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_text_box(slide, left, top, width, height, text, font_size=18, color=BLACK, bold=False, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox

def add_rich_text_box(slide, left, top, width, height):
    txBox = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    txBox.text_frame.word_wrap = True
    return txBox.text_frame

def add_para(tf, text, size=16, color=BLACK, bold=False, space_after=Pt(8), alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    if len(tf.paragraphs) == 1 and tf.paragraphs[0].text == "":
        p = tf.paragraphs[0]
    else:
        p = tf.add_paragraph()
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.space_after = space_after
    p.alignment = alignment
    return p

def add_bullet(tf, text, size=15, color=GRAY_700, level=0, bold=False, font_name="Calibri"):
    p = tf.add_paragraph()
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.level = level
    p.space_after = Pt(5)
    return p

def add_rounded_rect(slide, left, top, width, height, fill_color, border_color=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape

def add_slide_number(slide, num, total):
    add_text_box(slide, 12.0, 7.0, 1.2, 0.4, f"{num} / {total}", font_size=10, color=GRAY_500, alignment=PP_ALIGN.RIGHT)

def add_section_tag(slide, text):
    shape = add_rounded_rect(slide, 0.6, 0.4, len(text)*0.1 + 0.5, 0.35, BLUE_LIGHT, BLUE)
    shape.text_frame.paragraphs[0].text = text
    shape.text_frame.paragraphs[0].font.size = Pt(9)
    shape.text_frame.paragraphs[0].font.color.rgb = BLUE
    shape.text_frame.paragraphs[0].font.bold = True
    shape.text_frame.paragraphs[0].font.name = "Calibri"
    shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

TOTAL_SLIDES = 25

# ════════════════════════════════════════════════════════════════
# SLIDE 1: TITLE
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)

slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.06)).fill.solid()
slide.shapes[-1].fill.fore_color.rgb = BLUE
slide.shapes[-1].line.fill.background()

add_text_box(slide, 0.8, 1.5, 12, 1.0, "DataLens", font_size=60, color=BLACK, bold=True)
add_text_box(slide, 0.8, 2.6, 12, 0.6, "Universal Database Explorer", font_size=32, color=BLUE)
add_text_box(slide, 0.8, 3.5, 10, 0.9, "A full-stack application to connect, browse, query, and inspect\nmultiple databases from a single unified interface.", font_size=18, color=GRAY_600)

pills_y = 4.8
pill_labels = ["Java 21", "Spring Boot 3.3", "React 18", "Vite 6", "HikariCP", "JDBC"]
x_pos = 0.8
for label in pill_labels:
    w = len(label) * 0.11 + 0.4
    shape = add_rounded_rect(slide, x_pos, pills_y, w, 0.36, BG, GRAY_200)
    shape.text_frame.paragraphs[0].text = label
    shape.text_frame.paragraphs[0].font.size = Pt(11)
    shape.text_frame.paragraphs[0].font.color.rgb = GRAY_700
    shape.text_frame.paragraphs[0].font.name = "Consolas"
    shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    x_pos += w + 0.15

add_text_box(slide, 0.8, 5.7, 8, 0.5, "Niharika Bordoloi  |  Roll No: [Include later]", font_size=15, color=GRAY_700, bold=True)
add_text_box(slide, 0.8, 6.15, 6, 0.5, "College Project  |  100% Open Source  |  Single JAR Deployment", font_size=13, color=GRAY_500)

slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(5.3), Inches(2.0), Pt(3)).fill.solid()
slide.shapes[-1].fill.fore_color.rgb = BLUE
slide.shapes[-1].line.fill.background()

add_slide_number(slide, 1, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 2: TABLE OF CONTENTS
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "OVERVIEW")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "Agenda", font_size=40, color=BLACK, bold=True)

sections = [
    ("01", "What is DataLens?", "Problem statement, goals, and project scope"),
    ("02", "Understanding Databases", "What databases are, RDBMS concepts, SQL fundamentals"),
    ("03", "Database Deep Dive", "PostgreSQL, MySQL, MariaDB, SQLite, H2 — features and differences"),
    ("04", "Database Comparison", "Side-by-side analysis, when to use what"),
    ("05", "System Architecture (HLD)", "High-level design, component interactions, single-JAR approach"),
    ("06", "Data Flow Diagrams", "Connection flow, query execution flow, schema browsing flow"),
    ("07", "Detailed Design (LLD)", "Service layer, controller layer, DTO layer design"),
    ("08", "Backend Deep Dive", "Spring Boot, JDBC, HikariCP, REST APIs — implementation details"),
    ("09", "Frontend Deep Dive", "React, Vite, component architecture, state management"),
    ("10", "Technology Choices", "Why we chose each technology — advantages and trade-offs"),
    ("11", "Live Demo & Screenshots", "Application walkthrough"),
    ("12", "Deployment & DevOps", "Docker, cloud hosting, CI/CD considerations"),
    ("13", "Conclusion & Future Scope", "Summary, learnings, and what's next"),
]

tf = add_rich_text_box(slide, 0.6, 1.8, 12, 5.5)
for num, title, desc in sections:
    p = tf.add_paragraph()
    run1 = p.add_run()
    run1.text = f"  {num}   "
    run1.font.size = Pt(13)
    run1.font.color.rgb = BLUE
    run1.font.bold = True
    run1.font.name = "Consolas"
    run2 = p.add_run()
    run2.text = f"{title}  "
    run2.font.size = Pt(14)
    run2.font.color.rgb = BLACK
    run2.font.bold = True
    run2.font.name = "Calibri"
    run3 = p.add_run()
    run3.text = f"— {desc}"
    run3.font.size = Pt(12)
    run3.font.color.rgb = GRAY_600
    run3.font.name = "Calibri"
    p.space_after = Pt(5)

add_slide_number(slide, 2, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 3: WHAT IS DATALENS
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "01 — INTRODUCTION")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "What is DataLens?", font_size=40, color=BLACK, bold=True)

tf = add_rich_text_box(slide, 0.6, 1.9, 7.0, 2.0)
add_para(tf, "The Problem", size=18, color=BLUE, bold=True)
add_para(tf, "Developers and DBAs often juggle multiple tools to work with different databases. pgAdmin for PostgreSQL, MySQL Workbench for MySQL, DB Browser for SQLite — each with different interfaces, different workflows, and different learning curves.", size=14, color=GRAY_700, space_after=Pt(14))
add_para(tf, "The Solution", size=18, color=BLUE, bold=True)
add_para(tf, "DataLens is a unified database explorer that connects to any supported database through a single, consistent interface. Browse schemas, inspect table structures, run SQL queries — all from one place, in your browser.", size=14, color=GRAY_700)

box = add_rounded_rect(slide, 8.2, 1.9, 4.5, 4.5, BG, CARD_BORDER)
tf2 = add_rich_text_box(slide, 8.4, 2.1, 4.1, 4.1)
add_para(tf2, "Project Goals", size=16, color=BLACK, bold=True, space_after=Pt(12))
goals = [
    ("Single Interface", "One tool for 5 different databases"),
    ("Zero Config", "One command setup, no prerequisites"),
    ("Full Stack", "Java backend + React frontend"),
    ("Single JAR", "Everything packed in one executable"),
    ("Open Source", "No paid APIs, no vendor lock-in"),
    ("Educational", "Clean architecture, well-documented"),
]
for title, desc in goals:
    p = tf2.add_paragraph()
    run1 = p.add_run()
    run1.text = f"  ▸  {title}: "
    run1.font.size = Pt(12)
    run1.font.color.rgb = GREEN
    run1.font.bold = True
    run1.font.name = "Calibri"
    run2 = p.add_run()
    run2.text = desc
    run2.font.size = Pt(12)
    run2.font.color.rgb = GRAY_700
    run2.font.name = "Calibri"
    p.space_after = Pt(6)

add_slide_number(slide, 3, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 4: UNDERSTANDING DATABASES — FUNDAMENTALS
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "02 — DATABASE FUNDAMENTALS")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "What is a Database?", font_size=40, color=BLACK, bold=True)

tf = add_rich_text_box(slide, 0.6, 1.9, 6.0, 5.0)
add_para(tf, "A database is an organized collection of structured data stored electronically. It allows efficient storage, retrieval, modification, and deletion of data.", size=14, color=GRAY_700, space_after=Pt(16))

add_para(tf, "Key Concepts", size=18, color=BLUE, bold=True, space_after=Pt(8))
concepts = [
    ("Table (Relation)", "A structured set of rows and columns, like a spreadsheet. Each table stores one type of entity (e.g., 'employees', 'departments')."),
    ("Row (Record/Tuple)", "A single entry in a table. Each row represents one instance of the entity."),
    ("Column (Field/Attribute)", "A named property of the entity. Has a data type (INTEGER, VARCHAR, DATE, etc.) that constrains what values it can hold."),
    ("Primary Key (PK)", "A column (or set of columns) that uniquely identifies each row. No two rows can have the same PK value. Cannot be NULL."),
    ("Foreign Key (FK)", "A column that references the primary key of another table. Establishes relationships between tables (e.g., employee → department)."),
    ("Index", "A data structure that speeds up lookups. Like a book's index — instead of scanning every page, jump directly to the right one."),
    ("Schema", "A namespace that groups related tables. A database can have multiple schemas (e.g., 'public', 'hr', 'sales')."),
]
for title, desc in concepts:
    p = tf.add_paragraph()
    run1 = p.add_run()
    run1.text = f"{title}: "
    run1.font.size = Pt(12)
    run1.font.color.rgb = BLUE
    run1.font.bold = True
    run1.font.name = "Calibri"
    run2 = p.add_run()
    run2.text = desc
    run2.font.size = Pt(11)
    run2.font.color.rgb = GRAY_700
    run2.font.name = "Calibri"
    p.space_after = Pt(5)

box = add_rounded_rect(slide, 7.2, 1.9, 5.5, 5.0, BG, CARD_BORDER)
tf2 = add_rich_text_box(slide, 7.4, 2.1, 5.1, 4.6)
add_para(tf2, "RDBMS — Relational Database\nManagement System", size=15, color=BLACK, bold=True, space_after=Pt(10))
add_para(tf2, "An RDBMS manages data using the relational model — data is organized into tables with defined relationships between them.", size=12, color=GRAY_700, space_after=Pt(10))

add_para(tf2, "ACID Properties (Transaction Guarantees):", size=13, color=ORANGE, bold=True, space_after=Pt(6))
acid = [
    ("Atomicity", "Transactions are all-or-nothing. If any part fails, everything rolls back."),
    ("Consistency", "Data always moves from one valid state to another. Constraints are never violated."),
    ("Isolation", "Concurrent transactions don't interfere with each other."),
    ("Durability", "Once committed, data survives crashes, power failures, etc."),
]
for title, desc in acid:
    p = tf2.add_paragraph()
    run1 = p.add_run()
    run1.text = f"  {title}: "
    run1.font.size = Pt(11)
    run1.font.color.rgb = TEAL
    run1.font.bold = True
    run2 = p.add_run()
    run2.text = desc
    run2.font.size = Pt(11)
    run2.font.color.rgb = GRAY_700
    p.space_after = Pt(4)

add_para(tf2, "", size=6, color=WHITE, space_after=Pt(4))
add_para(tf2, "SQL (Structured Query Language) is the standard language for interacting with RDBMS. All 5 databases supported by DataLens use SQL.", size=11, color=GRAY_600, space_after=Pt(4))

add_slide_number(slide, 4, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 5: SQL FUNDAMENTALS
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "02 — DATABASE FUNDAMENTALS")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "SQL — The Language of Databases", font_size=40, color=BLACK, bold=True)

# DDL box
box = add_rounded_rect(slide, 0.6, 1.9, 5.8, 2.3, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 0.8, 2.0, 5.4, 2.0)
add_para(tf, "DDL — Data Definition Language", size=14, color=TEAL, bold=True, space_after=Pt(6))
add_para(tf, "Defines structure. Creates, modifies, or drops objects.", size=11, color=GRAY_700, space_after=Pt(6))
add_para(tf, "CREATE TABLE employees (\n  id INTEGER PRIMARY KEY,\n  name VARCHAR(100) NOT NULL,\n  salary DECIMAL(10,2)\n);", size=10, color=CODE_TEXT, font_name="Consolas", space_after=Pt(2))

# DML box
box = add_rounded_rect(slide, 6.8, 1.9, 5.8, 2.3, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 7.0, 2.0, 5.4, 2.0)
add_para(tf, "DML — Data Manipulation Language", size=14, color=ORANGE, bold=True, space_after=Pt(6))
add_para(tf, "Manipulates data. Inserts, updates, deletes rows.", size=11, color=GRAY_700, space_after=Pt(6))
add_para(tf, "INSERT INTO employees (name, salary)\nVALUES ('Alice', 120000);\n\nUPDATE employees SET salary = 130000\nWHERE name = 'Alice';", size=10, color=CODE_TEXT, font_name="Consolas", space_after=Pt(2))

# DQL box
box = add_rounded_rect(slide, 0.6, 4.5, 5.8, 2.5, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 0.8, 4.6, 5.4, 2.2)
add_para(tf, "DQL — Data Query Language", size=14, color=BLUE, bold=True, space_after=Pt(6))
add_para(tf, "Retrieves data. The most frequently used operation.", size=11, color=GRAY_700, space_after=Pt(6))
add_para(tf, "SELECT e.name, d.name AS dept, e.salary\nFROM employees e\nJOIN departments d ON e.dept_id = d.id\nWHERE e.salary > 100000\nORDER BY e.salary DESC;", size=10, color=CODE_TEXT, font_name="Consolas", space_after=Pt(2))

# DCL box
box = add_rounded_rect(slide, 6.8, 4.5, 5.8, 2.5, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 7.0, 4.6, 5.4, 2.2)
add_para(tf, "DCL & TCL", size=14, color=PURPLE, bold=True, space_after=Pt(6))
add_para(tf, "DCL controls access (GRANT, REVOKE).\nTCL manages transactions (COMMIT, ROLLBACK).", size=11, color=GRAY_700, space_after=Pt(6))
add_para(tf, "GRANT SELECT ON employees TO analyst;\n\nBEGIN TRANSACTION;\n  UPDATE accounts SET balance = balance - 500\n  WHERE id = 1;\n  UPDATE accounts SET balance = balance + 500\n  WHERE id = 2;\nCOMMIT;", size=10, color=CODE_TEXT, font_name="Consolas", space_after=Pt(2))

add_slide_number(slide, 5, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 6: POSTGRESQL DEEP DIVE
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "03 — DATABASE DEEP DIVE")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "PostgreSQL", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "The World's Most Advanced Open Source Relational Database", font_size=16, color=BLUE)

tf = add_rich_text_box(slide, 0.6, 2.2, 6.0, 5.0)
add_para(tf, "Overview", size=16, color=BLACK, bold=True, space_after=Pt(6))
add_para(tf, "PostgreSQL (often called 'Postgres') is a powerful, enterprise-grade RDBMS that has been actively developed for over 35 years. It's known for its reliability, feature richness, and standards compliance.", size=13, color=GRAY_700, space_after=Pt(12))

add_para(tf, "Key Features", size=16, color=BLACK, bold=True, space_after=Pt(6))
features = [
    "Full ACID compliance with MVCC (Multi-Version Concurrency Control)",
    "Advanced data types: JSON/JSONB, arrays, hstore, geometric, UUID",
    "Powerful indexing: B-tree, Hash, GiST, GIN, BRIN",
    "Full-text search built in (no external engine needed)",
    "Table inheritance and partitioning",
    "Extensible — custom types, operators, functions, languages",
    "Foreign Data Wrappers — query external data sources as tables",
    "Materialized views, CTEs, window functions",
]
for f in features:
    add_bullet(tf, f, size=11, color=GRAY_700)

box = add_rounded_rect(slide, 7.2, 2.2, 5.5, 2.2, BLUE_LIGHT, BLUE)
tf2 = add_rich_text_box(slide, 7.4, 2.3, 5.1, 2.0)
add_para(tf2, "In DataLens", size=14, color=BLUE, bold=True, space_after=Pt(6))
add_para(tf2, "JDBC Driver: postgresql 42.7.4\nDefault Port: 5432\nJDBC URL: jdbc:postgresql://host:port/db", size=11, color=GRAY_700, font_name="Consolas", space_after=Pt(8))
add_para(tf2, "Schema introspection uses DatabaseMetaData API. PostgreSQL fully supports getSchemas(), getTables(), getPrimaryKeys(), getImportedKeys().", size=11, color=GRAY_600)

box2 = add_rounded_rect(slide, 7.2, 4.7, 5.5, 2.2, BG, CARD_BORDER)
tf3 = add_rich_text_box(slide, 7.4, 4.8, 5.1, 2.0)
add_para(tf3, "Advantages", size=13, color=GREEN, bold=True, space_after=Pt(4))
add_bullet(tf3, "Most feature-rich open source RDBMS", size=11, color=GRAY_700)
add_bullet(tf3, "Excellent for complex queries and large datasets", size=11, color=GRAY_700)
add_bullet(tf3, "Strong community and ecosystem", size=11, color=GRAY_700)
add_para(tf3, "Limitations", size=13, color=RED, bold=True, space_after=Pt(4))
add_bullet(tf3, "Higher memory usage than MySQL for simple workloads", size=11, color=GRAY_700)
add_bullet(tf3, "Slightly slower for pure read-heavy, simple queries", size=11, color=GRAY_700)

add_slide_number(slide, 6, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 7: MYSQL DEEP DIVE
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "03 — DATABASE DEEP DIVE")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "MySQL", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "The World's Most Popular Open Source Database", font_size=16, color=BLUE)

tf = add_rich_text_box(slide, 0.6, 2.2, 6.0, 5.0)
add_para(tf, "Overview", size=16, color=BLACK, bold=True, space_after=Pt(6))
add_para(tf, "MySQL is the most widely used open source database, powering major platforms like Facebook, Twitter, YouTube, and Wikipedia. Acquired by Oracle in 2010, it remains the default choice for web applications worldwide.", size=13, color=GRAY_700, space_after=Pt(12))

add_para(tf, "Key Features", size=16, color=BLACK, bold=True, space_after=Pt(6))
features = [
    "InnoDB storage engine — ACID compliant, row-level locking",
    "Replication: master-slave, group replication, InnoDB Cluster",
    "JSON data type with path-based queries",
    "Full-text search and spatial data support",
    "Query cache (historically) and buffer pool for performance",
    "Pluggable storage engines (InnoDB, MyISAM, Memory, etc.)",
    "Extensive tooling ecosystem (Workbench, phpMyAdmin, etc.)",
    "Widely supported by hosting providers and cloud platforms",
]
for f in features:
    add_bullet(tf, f, size=11, color=GRAY_700)

box = add_rounded_rect(slide, 7.2, 2.2, 5.5, 2.2, ORANGE_LIGHT, ORANGE)
tf2 = add_rich_text_box(slide, 7.4, 2.3, 5.1, 2.0)
add_para(tf2, "In DataLens", size=14, color=ORANGE, bold=True, space_after=Pt(6))
add_para(tf2, "JDBC Driver: mysql-connector-j 9.1.0\nDefault Port: 3306\nJDBC URL: jdbc:mysql://host:port/db\n  ?allowPublicKeyRetrieval=true", size=11, color=GRAY_700, font_name="Consolas", space_after=Pt(8))
add_para(tf2, "MySQL uses catalogs instead of schemas. DataLens handles this transparently — getCatalogs() is called when schemas are unavailable.", size=11, color=GRAY_600)

box2 = add_rounded_rect(slide, 7.2, 4.7, 5.5, 2.2, BG, CARD_BORDER)
tf3 = add_rich_text_box(slide, 7.4, 4.8, 5.1, 2.0)
add_para(tf3, "Advantages", size=13, color=GREEN, bold=True, space_after=Pt(4))
add_bullet(tf3, "Fastest for simple read-heavy workloads", size=11, color=GRAY_700)
add_bullet(tf3, "Largest community and hosting support", size=11, color=GRAY_700)
add_bullet(tf3, "Easy to set up and manage", size=11, color=GRAY_700)
add_para(tf3, "Limitations", size=13, color=RED, bold=True, space_after=Pt(4))
add_bullet(tf3, "Less feature-rich than PostgreSQL for complex operations", size=11, color=GRAY_700)
add_bullet(tf3, "Oracle ownership raises long-term concerns", size=11, color=GRAY_700)

add_slide_number(slide, 7, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 8: MARIADB DEEP DIVE
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "03 — DATABASE DEEP DIVE")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "MariaDB", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "The MySQL Fork — Community-Driven, Feature-Enhanced", font_size=16, color=BLUE)

tf = add_rich_text_box(slide, 0.6, 2.2, 6.0, 4.8)
add_para(tf, "Overview", size=16, color=BLACK, bold=True, space_after=Pt(6))
add_para(tf, "MariaDB was created by the original MySQL founder (Michael 'Monty' Widenius) after Oracle's acquisition of MySQL. It is a drop-in replacement for MySQL — same SQL syntax, same tools, same protocol — but with added features and community governance.", size=13, color=GRAY_700, space_after=Pt(12))

add_para(tf, "Key Differences from MySQL", size=16, color=BLACK, bold=True, space_after=Pt(6))
features = [
    "Aria storage engine — crash-safe replacement for MyISAM",
    "ColumnStore — columnar storage for analytics workloads",
    "Galera Cluster — synchronous multi-master replication built-in",
    "More open source storage engines (TokuDB, Spider, Connect)",
    "Faster query optimizer with subquery and join improvements",
    "Truly open source — no proprietary enterprise-only features",
    "Thread pool (free) — MySQL charges for this in Enterprise",
    "Binary-compatible with MySQL (same wire protocol)",
]
for f in features:
    add_bullet(tf, f, size=11, color=GRAY_700)

box = add_rounded_rect(slide, 7.2, 2.2, 5.5, 2.0, PURPLE_LIGHT, PURPLE)
tf2 = add_rich_text_box(slide, 7.4, 2.3, 5.1, 1.8)
add_para(tf2, "In DataLens", size=14, color=PURPLE, bold=True, space_after=Pt(6))
add_para(tf2, "JDBC Driver: mariadb-java-client 3.5.1\nDefault Port: 3306\nJDBC URL: jdbc:mariadb://host:port/db", size=11, color=GRAY_700, font_name="Consolas", space_after=Pt(8))
add_para(tf2, "Uses its own JDBC driver (not MySQL's). MariaDB's metadata API behavior mirrors MySQL — catalog-based schema discovery.", size=11, color=GRAY_600)

box2 = add_rounded_rect(slide, 7.2, 4.5, 5.5, 2.4, BG, CARD_BORDER)
tf3 = add_rich_text_box(slide, 7.4, 4.6, 5.1, 2.2)
add_para(tf3, "Why It Exists", size=13, color=ORANGE, bold=True, space_after=Pt(4))
add_para(tf3, "When Oracle bought Sun Microsystems (which owned MySQL), the community feared Oracle might restrict MySQL's open-source nature. Monty forked MySQL to guarantee it stays free forever. Linux distributions like Red Hat, Debian, and Arch now ship MariaDB as default.", size=11, color=GRAY_700, space_after=Pt(8))
add_para(tf3, "Advantages", size=13, color=GREEN, bold=True, space_after=Pt(4))
add_bullet(tf3, "Drop-in MySQL replacement with extra features", size=11, color=GRAY_700)
add_para(tf3, "Limitations", size=13, color=RED, bold=True, space_after=Pt(4))
add_bullet(tf3, "Diverging from MySQL in newer versions", size=11, color=GRAY_700)

add_slide_number(slide, 8, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 9: SQLITE DEEP DIVE
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "03 — DATABASE DEEP DIVE")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "SQLite", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "The Most Deployed Database in the World", font_size=16, color=BLUE)

tf = add_rich_text_box(slide, 0.6, 2.2, 6.0, 4.8)
add_para(tf, "Overview", size=16, color=BLACK, bold=True, space_after=Pt(6))
add_para(tf, "SQLite is not a client-server database. It's an embedded database engine that reads and writes directly to a single file on disk. It requires zero configuration — no server process, no setup, no administration. Every smartphone, browser, and operating system ships with SQLite.", size=13, color=GRAY_700, space_after=Pt(12))

add_para(tf, "Key Characteristics", size=16, color=BLACK, bold=True, space_after=Pt(6))
features = [
    "Serverless — no separate process, runs in-process",
    "Zero configuration — no setup, no users, no permissions",
    "Single file — entire database is one portable file",
    "Cross-platform — file format works on any OS/architecture",
    "ACID compliant — even across power failures (journal/WAL)",
    "~600KB library — extremely small footprint",
    "Self-contained — no external dependencies",
    "Public domain — no license restrictions whatsoever",
]
for f in features:
    add_bullet(tf, f, size=11, color=GRAY_700)

box = add_rounded_rect(slide, 7.2, 2.2, 5.5, 2.0, GREEN_LIGHT, GREEN)
tf2 = add_rich_text_box(slide, 7.4, 2.3, 5.1, 1.8)
add_para(tf2, "In DataLens", size=14, color=GREEN, bold=True, space_after=Pt(6))
add_para(tf2, "JDBC Driver: sqlite-jdbc 3.47.1.0\nNo port needed — file path only\nJDBC URL: jdbc:sqlite:/path/to/file.db", size=11, color=GRAY_700, font_name="Consolas", space_after=Pt(8))
add_para(tf2, "SQLite doesn't have schemas — DataLens maps the single namespace as 'main'. System tables (sqlite_*) are filtered out.", size=11, color=GRAY_600)

box2 = add_rounded_rect(slide, 7.2, 4.5, 5.5, 2.4, BG, CARD_BORDER)
tf3 = add_rich_text_box(slide, 7.4, 4.6, 5.1, 2.2)
add_para(tf3, "Where SQLite is Used", size=13, color=ORANGE, bold=True, space_after=Pt(4))
add_para(tf3, "Every Android and iOS device, every Chrome/Firefox/Safari browser, Skype, iTunes, Dropbox, Adobe Lightroom, most embedded systems. There are estimated 1+ trillion SQLite databases in active use.", size=11, color=GRAY_700, space_after=Pt(8))
add_para(tf3, "Advantages", size=13, color=GREEN, bold=True, space_after=Pt(4))
add_bullet(tf3, "Simplest possible setup — just a file", size=11, color=GRAY_700)
add_para(tf3, "Limitations", size=13, color=RED, bold=True, space_after=Pt(4))
add_bullet(tf3, "No concurrent write access, no user management", size=11, color=GRAY_700)

add_slide_number(slide, 9, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 10: H2 DEEP DIVE
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "03 — DATABASE DEEP DIVE")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "H2 Database", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "The Java-Native Embedded Database", font_size=16, color=BLUE)

tf = add_rich_text_box(slide, 0.6, 2.2, 6.0, 4.8)
add_para(tf, "Overview", size=16, color=BLACK, bold=True, space_after=Pt(6))
add_para(tf, "H2 is a lightweight, Java-native database that can run embedded in a Java application or as a standalone server. It's written entirely in Java, making it the natural choice for testing, prototyping, and development in Java ecosystems.", size=13, color=GRAY_700, space_after=Pt(12))

add_para(tf, "Key Features", size=16, color=BLACK, bold=True, space_after=Pt(6))
features = [
    "In-memory mode — entire DB lives in RAM, blazing fast for tests",
    "Embedded mode — runs inside your Java process, no server",
    "Server mode — can run as a standalone TCP server",
    "Compatibility modes — can emulate MySQL, PostgreSQL, Oracle SQL",
    "Web console — built-in browser-based SQL editor",
    "Pure Java — single 2.5MB JAR, no native libraries",
    "Full SQL support — views, triggers, stored procedures",
    "Automatic mixed mode — file + TCP access simultaneously",
]
for f in features:
    add_bullet(tf, f, size=11, color=GRAY_700)

box = add_rounded_rect(slide, 7.2, 2.2, 5.5, 2.0, TEAL_LIGHT, TEAL)
tf2 = add_rich_text_box(slide, 7.4, 2.3, 5.1, 1.8)
add_para(tf2, "In DataLens", size=14, color=TEAL, bold=True, space_after=Pt(6))
add_para(tf2, "JDBC Driver: h2 2.3.232\nNo port needed — file path only\nJDBC URL: jdbc:h2:/path/to/file\n  or  jdbc:h2:mem:dbname", size=11, color=GRAY_700, font_name="Consolas", space_after=Pt(8))
add_para(tf2, "H2 supports full schema introspection via JDBC metadata. Creates the database file automatically if it doesn't exist.", size=11, color=GRAY_600)

box2 = add_rounded_rect(slide, 7.2, 4.5, 5.5, 2.4, BG, CARD_BORDER)
tf3 = add_rich_text_box(slide, 7.4, 4.6, 5.1, 2.2)
add_para(tf3, "Common Use Cases", size=13, color=ORANGE, bold=True, space_after=Pt(4))
add_para(tf3, "Spring Boot's default test database. Hibernate/JPA integration testing. Quick prototyping when you need a real SQL database without installing anything.", size=11, color=GRAY_700, space_after=Pt(8))
add_para(tf3, "Advantages", size=13, color=GREEN, bold=True, space_after=Pt(4))
add_bullet(tf3, "Perfect for Java testing — no external dependencies", size=11, color=GRAY_700)
add_para(tf3, "Limitations", size=13, color=RED, bold=True, space_after=Pt(4))
add_bullet(tf3, "Not designed for production with high concurrency", size=11, color=GRAY_700)

add_slide_number(slide, 10, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 11: DATABASE COMPARISON TABLE
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "04 — COMPARISON")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "Database Comparison", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "Side-by-side analysis of all five supported databases", font_size=16, color=GRAY_600)

headers = ["Feature", "PostgreSQL", "MySQL", "MariaDB", "SQLite", "H2"]
rows = [
    ["Type", "Client-Server", "Client-Server", "Client-Server", "Embedded (file)", "Embedded/Server"],
    ["License", "PostgreSQL (BSD)", "GPL v2", "GPL v2", "Public Domain", "EPL / MPL"],
    ["ACID Compliant", "Yes (full)", "Yes (InnoDB)", "Yes (InnoDB)", "Yes", "Yes"],
    ["Max DB Size", "Unlimited", "256 TB", "Unlimited", "281 TB", "4 TB"],
    ["Concurrency", "Excellent (MVCC)", "Good (InnoDB)", "Good (InnoDB)", "Limited (single)", "Limited"],
    ["JSON Support", "JSONB (indexed)", "JSON type", "JSON type", "JSON functions", "JSON type"],
    ["Replication", "Streaming, logical", "Master-slave", "Galera cluster", "None", "None"],
    ["Best For", "Complex apps", "Web apps", "MySQL alternative", "Mobile/embedded", "Java testing"],
    ["Default Port", "5432", "3306", "3306", "N/A (file)", "N/A (embedded)"],
    ["Written In", "C", "C/C++", "C/C++", "C", "Java"],
]

table_left = 0.6
table_top = 2.2
col_widths = [1.8, 2.1, 2.1, 2.1, 2.1, 2.1]
row_h = 0.4

for ci, h in enumerate(headers):
    x = table_left + sum(col_widths[:ci])
    shape = add_rounded_rect(slide, x, table_top, col_widths[ci]-0.02, row_h, TABLE_HEADER)
    shape.text_frame.paragraphs[0].text = h
    shape.text_frame.paragraphs[0].font.size = Pt(11)
    shape.text_frame.paragraphs[0].font.color.rgb = WHITE
    shape.text_frame.paragraphs[0].font.bold = True
    shape.text_frame.paragraphs[0].font.name = "Calibri"
    shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

for ri, row in enumerate(rows):
    y = table_top + (ri + 1) * row_h
    bg = TABLE_EVEN if ri % 2 == 0 else TABLE_ODD
    for ci, cell in enumerate(row):
        x = table_left + sum(col_widths[:ci])
        shape = add_rounded_rect(slide, x, y, col_widths[ci]-0.02, row_h, bg)
        shape.text_frame.paragraphs[0].text = cell
        shape.text_frame.paragraphs[0].font.size = Pt(10)
        shape.text_frame.paragraphs[0].font.color.rgb = BLACK if ci == 0 else GRAY_700
        shape.text_frame.paragraphs[0].font.bold = (ci == 0)
        shape.text_frame.paragraphs[0].font.name = "Calibri"
        shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

add_slide_number(slide, 11, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 12: WHEN TO USE WHAT
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "04 — COMPARISON")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "When to Use What?", font_size=40, color=BLACK, bold=True)

dbs = [
    ("PostgreSQL", BLUE, BLUE_LIGHT, "Choose when you need...", [
        "Complex queries with joins, subqueries, CTEs",
        "Advanced data types (JSONB, arrays, geospatial)",
        "Strict data integrity and standards compliance",
        "Analytics and data warehousing workloads",
    ]),
    ("MySQL", ORANGE, ORANGE_LIGHT, "Choose when you need...", [
        "Simple, fast read-heavy web applications",
        "Maximum hosting provider support",
        "Large existing ecosystem of tools",
        "WordPress, Drupal, or LAMP stack",
    ]),
    ("SQLite", GREEN, GREEN_LIGHT, "Choose when you need...", [
        "Embedded database in mobile/desktop apps",
        "Quick prototyping without any setup",
        "Single-user applications or testing",
        "Portable database (just copy the file)",
    ]),
    ("MariaDB", PURPLE, PURPLE_LIGHT, "Choose when you need...", [
        "MySQL compatibility without Oracle",
        "Galera Cluster for multi-master",
        "Linux distribution default DB",
        "Thread pooling without enterprise license",
    ]),
    ("H2", TEAL, TEAL_LIGHT, "Choose when you need...", [
        "In-memory DB for Java unit tests",
        "Quick prototyping in Spring Boot",
        "Emulating MySQL/PostgreSQL in tests",
        "Zero-install embedded Java database",
    ]),
]

x_positions = [0.3, 2.8, 5.3, 7.8, 10.3]
for i, (name, color, light_color, subtitle, items) in enumerate(dbs):
    x = x_positions[i]
    box = add_rounded_rect(slide, x, 1.9, 2.3, 5.0, light_color, color)
    tf = add_rich_text_box(slide, x + 0.15, 2.0, 2.0, 4.8)
    add_para(tf, name, size=16, color=color, bold=True, space_after=Pt(6))
    add_para(tf, subtitle, size=10, color=GRAY_600, space_after=Pt(8))
    for item in items:
        p = tf.add_paragraph()
        p.text = f"▸  {item}"
        p.font.size = Pt(10)
        p.font.color.rgb = GRAY_700
        p.font.name = "Calibri"
        p.space_after = Pt(5)

add_slide_number(slide, 12, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 13: HIGH LEVEL ARCHITECTURE
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "05 — ARCHITECTURE (HLD)")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "System Architecture", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "High-Level Design — Single JAR, Multi-Database", font_size=16, color=GRAY_600)

# Browser layer
box = add_rounded_rect(slide, 2.0, 2.2, 9.0, 0.6, BLUE_LIGHT, BLUE)
box.text_frame.paragraphs[0].text = "Browser (React SPA)  —  http://localhost:8085"
box.text_frame.paragraphs[0].font.size = Pt(13)
box.text_frame.paragraphs[0].font.color.rgb = BLUE
box.text_frame.paragraphs[0].font.bold = True
box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

add_text_box(slide, 6.2, 2.8, 1, 0.4, "▼ HTTP", font_size=11, color=GRAY_500, alignment=PP_ALIGN.CENTER)

# JAR box
jar = add_rounded_rect(slide, 1.0, 3.2, 11.0, 3.2, BG, CARD_BORDER)
add_text_box(slide, 1.2, 3.25, 4, 0.35, "Single JAR (~45MB) — Embedded Tomcat", font_size=11, color=GRAY_600)

# Static Assets
sa = add_rounded_rect(slide, 1.3, 3.7, 3.2, 1.2, WHITE, BLUE)
tf = add_rich_text_box(slide, 1.5, 3.75, 2.8, 1.0)
add_para(tf, "Static Assets", size=12, color=BLUE, bold=True, space_after=Pt(4))
add_para(tf, "index.html\n/assets/*.js\n/assets/*.css", size=10, color=GRAY_700, font_name="Consolas")

# REST API
ra = add_rounded_rect(slide, 4.8, 3.7, 3.2, 1.2, WHITE, GREEN)
tf = add_rich_text_box(slide, 5.0, 3.75, 2.8, 1.0)
add_para(tf, "REST API", size=12, color=GREEN, bold=True, space_after=Pt(4))
add_para(tf, "/api/connections\n/api/schema\n/api/query", size=10, color=GRAY_700, font_name="Consolas")

# Service Layer
sl = add_rounded_rect(slide, 8.3, 3.7, 3.4, 1.2, WHITE, ORANGE)
tf = add_rich_text_box(slide, 8.5, 3.75, 3.0, 1.0)
add_para(tf, "Service Layer", size=12, color=ORANGE, bold=True, space_after=Pt(4))
add_para(tf, "ConnectionService\nSchemaService\nQueryService", size=10, color=GRAY_700, font_name="Consolas")

# HikariCP pool
pool = add_rounded_rect(slide, 1.3, 5.2, 10.4, 0.7, PURPLE_LIGHT, PURPLE)
pool.text_frame.paragraphs[0].text = "JDBC Connection Pool (HikariCP)  —  one pool per active connection"
pool.text_frame.paragraphs[0].font.size = Pt(12)
pool.text_frame.paragraphs[0].font.color.rgb = PURPLE
pool.text_frame.paragraphs[0].font.bold = True
pool.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

add_text_box(slide, 6.0, 6.3, 1.5, 0.3, "▼ JDBC", font_size=11, color=GRAY_500, alignment=PP_ALIGN.CENTER)

# Database boxes
db_labels = ["PostgreSQL", "MySQL", "MariaDB", "SQLite", "H2"]
db_colors = [BLUE, ORANGE, PURPLE, GREEN, TEAL]
db_lights = [BLUE_LIGHT, ORANGE_LIGHT, PURPLE_LIGHT, GREEN_LIGHT, TEAL_LIGHT]
db_x = [1.5, 3.8, 6.1, 8.4, 10.4]
for i, (label, color, light) in enumerate(zip(db_labels, db_colors, db_lights)):
    box = add_rounded_rect(slide, db_x[i], 6.6, 1.8, 0.5, light, color)
    box.text_frame.paragraphs[0].text = label
    box.text_frame.paragraphs[0].font.size = Pt(11)
    box.text_frame.paragraphs[0].font.color.rgb = color
    box.text_frame.paragraphs[0].font.bold = True
    box.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

add_slide_number(slide, 13, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 14: DFD — CONNECTION FLOW
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "06 — DATA FLOW DIAGRAMS")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "DFD 1: Database Connection Flow", font_size=40, color=BLACK, bold=True)

steps = [
    ("1", "User fills form", "Connection name, type,\nhost, port, credentials", BLUE),
    ("2", "POST /api/connections", "Frontend sends JSON\nrequest to REST API", GREEN),
    ("3", "Build JDBC URL", "ConnectionService maps\ntype → JDBC URL pattern", ORANGE),
    ("4", "Create HikariPool", "HikariDataSource created\nwith JDBC URL + creds", PURPLE),
    ("5", "Test Connection", "Pool opens a connection\nto verify DB is reachable", TEAL),
    ("6", "Store & Return", "Pool stored in HashMap,\nConnectionInfo returned", BLUE),
    ("7", "Fetch Schema", "GET /api/schema/{id}\nloads schema tree", GREEN),
    ("8", "Render Sidebar", "Schema tree displayed\nin sidebar component", ORANGE),
]

for i, (num, title, desc, color) in enumerate(steps):
    row = i // 4
    col = i % 4
    x = 0.4 + col * 3.15
    y = 2.0 + row * 2.6

    box = add_rounded_rect(slide, x, y, 2.9, 2.2, BG, CARD_BORDER)

    circ = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.1), Inches(y + 0.1), Inches(0.35), Inches(0.35))
    circ.fill.solid()
    circ.fill.fore_color.rgb = color
    circ.line.fill.background()
    circ.text_frame.paragraphs[0].text = num
    circ.text_frame.paragraphs[0].font.size = Pt(12)
    circ.text_frame.paragraphs[0].font.color.rgb = WHITE
    circ.text_frame.paragraphs[0].font.bold = True
    circ.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    tf = add_rich_text_box(slide, x + 0.15, y + 0.55, 2.6, 1.5)
    add_para(tf, title, size=13, color=BLACK, bold=True, space_after=Pt(4))
    add_para(tf, desc, size=11, color=GRAY_700)

    if col < 3:
        add_text_box(slide, x + 2.9, y + 0.9, 0.3, 0.3, "→", font_size=16, color=GRAY_400, alignment=PP_ALIGN.CENTER)
    if col == 3 and row == 0:
        add_text_box(slide, x + 1.2, y + 2.2, 0.5, 0.3, "↓", font_size=16, color=GRAY_400, alignment=PP_ALIGN.CENTER)

add_slide_number(slide, 14, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 15: DFD — QUERY EXECUTION FLOW
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "06 — DATA FLOW DIAGRAMS")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "DFD 2: Query Execution Flow", font_size=40, color=BLACK, bold=True)

steps = [
    ("1", "Write SQL", "User types SQL in\nQueryEditor textarea.\nCmd+Enter to execute.", BLUE),
    ("2", "POST /api/query", "Frontend sends:\n{connectionId, sql, limit}\nto QueryController.", GREEN),
    ("3", "Get Pool", "QueryService looks up\nthe HikariDataSource\nfrom ConcurrentHashMap.", ORANGE),
    ("4", "Execute SQL", "Statement.setMaxRows(limit)\nStatement.execute(sql)\nStarts timing.", PURPLE),
    ("5", "Process Results", "Map ResultSet →\nList<Map<String,Object>>\nExtract column metadata.", TEAL),
    ("6", "Return JSON", "QueryResult with columns,\nrows, rowCount, and\nexecutionTimeMs.", BLUE),
]

for i, (num, title, desc, color) in enumerate(steps):
    col = i % 3
    row = i // 3
    x = 0.6 + col * 4.1
    y = 2.0 + row * 2.7
    box = add_rounded_rect(slide, x, y, 3.8, 2.3, BG, CARD_BORDER)
    circ = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.15), Inches(y + 0.15), Inches(0.4), Inches(0.4))
    circ.fill.solid()
    circ.fill.fore_color.rgb = color
    circ.line.fill.background()
    circ.text_frame.paragraphs[0].text = num
    circ.text_frame.paragraphs[0].font.size = Pt(14)
    circ.text_frame.paragraphs[0].font.color.rgb = WHITE
    circ.text_frame.paragraphs[0].font.bold = True
    circ.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    tf = add_rich_text_box(slide, x + 0.15, y + 0.7, 3.5, 1.5)
    add_para(tf, title, size=14, color=BLACK, bold=True, space_after=Pt(6))
    add_para(tf, desc, size=11, color=GRAY_700, font_name="Calibri")

    if col < 2:
        add_text_box(slide, x + 3.8, y + 1.0, 0.3, 0.3, "→", font_size=18, color=GRAY_400, alignment=PP_ALIGN.CENTER)

add_slide_number(slide, 15, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 16: DFD — SCHEMA BROWSING FLOW
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "06 — DATA FLOW DIAGRAMS")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "DFD 3: Table Structure Browsing", font_size=40, color=BLACK, bold=True)

steps = [
    ("1", "Click Table", "User clicks a table name\nin the sidebar tree.", BLUE),
    ("2", "API Request", "GET /api/schema/{id}/\ntables/{schema}/{table}", GREEN),
    ("3", "Get Primary Keys", "DatabaseMetaData\n.getPrimaryKeys()\n→ Set<String> pkColumns", ORANGE),
    ("4", "Get Columns", "DatabaseMetaData\n.getColumns()\n→ List<ColumnMeta>", PURPLE),
    ("5", "Get Indexes", "DatabaseMetaData\n.getIndexInfo()\n→ List<IndexInfo>", TEAL),
    ("6", "Get Foreign Keys", "DatabaseMetaData\n.getImportedKeys()\n→ List<ForeignKeyInfo>", BLUE),
]

for i, (num, title, desc, color) in enumerate(steps):
    col = i % 3
    row = i // 3
    x = 0.6 + col * 4.1
    y = 2.0 + row * 2.7
    box = add_rounded_rect(slide, x, y, 3.8, 2.3, BG, CARD_BORDER)
    circ = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x + 0.15), Inches(y + 0.15), Inches(0.4), Inches(0.4))
    circ.fill.solid()
    circ.fill.fore_color.rgb = color
    circ.line.fill.background()
    circ.text_frame.paragraphs[0].text = num
    circ.text_frame.paragraphs[0].font.size = Pt(14)
    circ.text_frame.paragraphs[0].font.color.rgb = WHITE
    circ.text_frame.paragraphs[0].font.bold = True
    circ.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER

    tf = add_rich_text_box(slide, x + 0.15, y + 0.7, 3.5, 1.5)
    add_para(tf, title, size=14, color=BLACK, bold=True, space_after=Pt(6))
    add_para(tf, desc, size=11, color=GRAY_700, font_name="Consolas")

    if col < 2:
        add_text_box(slide, x + 3.8, y + 1.0, 0.3, 0.3, "→", font_size=18, color=GRAY_400, alignment=PP_ALIGN.CENTER)

tf = add_rich_text_box(slide, 0.6, 6.8, 12, 0.5)
add_para(tf, "The JDBC DatabaseMetaData API provides a unified interface across all databases — the same code works for PostgreSQL, MySQL, SQLite, MariaDB, and H2.", size=12, color=GRAY_600, alignment=PP_ALIGN.CENTER)

add_slide_number(slide, 16, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 17: LLD — SERVICE LAYER
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "07 — DETAILED DESIGN (LLD)")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "Low-Level Design", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "Backend Layer Architecture — Controllers, Services, DTOs", font_size=16, color=GRAY_600)

# Controller layer
box = add_rounded_rect(slide, 0.6, 2.2, 3.8, 4.5, BLUE_LIGHT, BLUE)
tf = add_rich_text_box(slide, 0.8, 2.3, 3.4, 4.2)
add_para(tf, "Controller Layer", size=16, color=BLUE, bold=True, space_after=Pt(4))
add_para(tf, "@RestController — thin HTTP handlers", size=10, color=GRAY_600, space_after=Pt(10))

add_para(tf, "ConnectionController", size=12, color=BLACK, bold=True, space_after=Pt(4))
add_para(tf, "POST /api/connections\nGET  /api/connections\nGET  /api/connections/{id}\nDEL  /api/connections/{id}", size=10, color=GRAY_700, font_name="Consolas", space_after=Pt(10))

add_para(tf, "SchemaController", size=12, color=BLACK, bold=True, space_after=Pt(4))
add_para(tf, "GET /api/schema/{connId}\nGET /api/schema/{connId}/\n    tables/{schema}/{table}", size=10, color=GRAY_700, font_name="Consolas", space_after=Pt(10))

add_para(tf, "QueryController", size=12, color=BLACK, bold=True, space_after=Pt(4))
add_para(tf, "POST /api/query", size=10, color=GRAY_700, font_name="Consolas")

# Service layer
box = add_rounded_rect(slide, 4.7, 2.2, 3.8, 4.5, GREEN_LIGHT, GREEN)
tf = add_rich_text_box(slide, 4.9, 2.3, 3.4, 4.2)
add_para(tf, "Service Layer", size=16, color=GREEN, bold=True, space_after=Pt(4))
add_para(tf, "@Service — all business logic lives here", size=10, color=GRAY_600, space_after=Pt(10))

add_para(tf, "ConnectionService", size=12, color=BLACK, bold=True, space_after=Pt(4))
add_para(tf, "• ConcurrentHashMap<id, pool>\n• buildJdbcUrl(type, host, port)\n• HikariDataSource per connection\n• connect / disconnect / getAll", size=10, color=GRAY_700, font_name="Consolas", space_after=Pt(10))

add_para(tf, "SchemaService", size=12, color=BLACK, bold=True, space_after=Pt(4))
add_para(tf, "• DatabaseMetaData introspection\n• getOverview() → full schema tree\n• getTableInfo() → columns, PKs,\n  indexes, foreign keys", size=10, color=GRAY_700, font_name="Consolas", space_after=Pt(10))

add_para(tf, "QueryService", size=12, color=BLACK, bold=True, space_after=Pt(4))
add_para(tf, "• execute(connId, sql, limit)\n• ResultSet → List<Map> mapping\n• Execution time measurement", size=10, color=GRAY_700, font_name="Consolas")

# DTO layer
box = add_rounded_rect(slide, 8.8, 2.2, 3.8, 4.5, ORANGE_LIGHT, ORANGE)
tf = add_rich_text_box(slide, 9.0, 2.3, 3.4, 4.2)
add_para(tf, "DTO Layer", size=16, color=ORANGE, bold=True, space_after=Pt(4))
add_para(tf, "Java Records — immutable data carriers", size=10, color=GRAY_600, space_after=Pt(10))

dtos = [
    ("Request DTOs", "ConnectionRequest\nQueryRequest"),
    ("Response DTOs", "ConnectionInfo\nQueryResult\nSchemaOverview\nSchemaGroup\nTableInfo"),
    ("Metadata DTOs", "ColumnMeta\nTableSummary\nIndexInfo\nForeignKeyInfo"),
    ("Error DTO", "ErrorResponse"),
]
for title, items in dtos:
    add_para(tf, title, size=12, color=BLACK, bold=True, space_after=Pt(3))
    add_para(tf, items, size=10, color=GRAY_700, font_name="Consolas", space_after=Pt(8))

add_slide_number(slide, 17, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 18: BACKEND DEEP DIVE
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "08 — BACKEND DEEP DIVE")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "Backend Implementation", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "Spring Boot + JDBC + HikariCP — How It All Fits Together", font_size=16, color=GRAY_600)

# Spring Boot
box = add_rounded_rect(slide, 0.6, 2.2, 6.0, 2.3, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 0.8, 2.3, 5.6, 2.0)
add_para(tf, "Spring Boot 3.3", size=16, color=BLUE, bold=True, space_after=Pt(6))
add_para(tf, "Spring Boot is an opinionated framework that auto-configures a production-ready Spring application. We use it for:", size=12, color=GRAY_700, space_after=Pt(6))
items = [
    "Embedded Tomcat — no external server installation",
    "Auto-configuration — convention over configuration",
    "@RestController — declarative REST API endpoints",
    "@RestControllerAdvice — centralized error handling",
    "Static resource serving — React app served from classpath",
]
for item in items:
    add_bullet(tf, item, size=11, color=GRAY_700)

# JDBC
box = add_rounded_rect(slide, 6.9, 2.2, 5.8, 2.3, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 7.1, 2.3, 5.4, 2.0)
add_para(tf, "JDBC (Java Database Connectivity)", size=16, color=GREEN, bold=True, space_after=Pt(6))
add_para(tf, "JDBC is Java's standard API for database access. We use raw JDBC (no ORM) because:", size=12, color=GRAY_700, space_after=Pt(6))
items = [
    "DatabaseMetaData API — introspect any database's structure",
    "No object mapping needed — we pass raw data to frontend",
    "Full control over SQL execution and result processing",
    "Works identically across all 5 database types",
    "Lighter weight than JPA/Hibernate for this use case",
]
for item in items:
    add_bullet(tf, item, size=11, color=GRAY_700)

# HikariCP
box = add_rounded_rect(slide, 0.6, 4.8, 6.0, 2.2, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 0.8, 4.9, 5.6, 2.0)
add_para(tf, "HikariCP Connection Pooling", size=16, color=PURPLE, bold=True, space_after=Pt(6))
add_para(tf, "Opening a database connection is expensive (~200-500ms). HikariCP maintains a pool of pre-opened connections:", size=12, color=GRAY_700, space_after=Pt(6))
items = [
    "Connections are borrowed, used, then returned to the pool",
    "Pool validates connections before lending (no stale connections)",
    "One HikariDataSource per user connection (isolated pools)",
    "Spring Boot's default pool — battle-tested in production",
]
for item in items:
    add_bullet(tf, item, size=11, color=GRAY_700)

# Cross-DB compat
box = add_rounded_rect(slide, 6.9, 4.8, 5.8, 2.2, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 7.1, 4.9, 5.4, 2.0)
add_para(tf, "Cross-Database Compatibility", size=16, color=ORANGE, bold=True, space_after=Pt(6))
add_para(tf, "Different databases handle schemas differently. Our SchemaService adapts:", size=12, color=GRAY_700, space_after=Pt(6))
items = [
    "PostgreSQL: uses getSchemas() (true schema support)",
    "MySQL/MariaDB: uses getCatalogs() (schemas = catalogs)",
    "SQLite: single namespace mapped as 'main'",
    "System tables filtered: pg_*, sqlite_*, information_schema",
    "isSchemaBasedDb() switch for DB-specific behavior",
]
for item in items:
    add_bullet(tf, item, size=11, color=GRAY_700)

add_slide_number(slide, 18, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 19: FRONTEND DEEP DIVE
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "09 — FRONTEND DEEP DIVE")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "Frontend Implementation", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "React 18 + Vite 6 — Component Architecture & State Management", font_size=16, color=GRAY_600)

# React
box = add_rounded_rect(slide, 0.6, 2.2, 4.0, 4.8, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 0.8, 2.3, 3.6, 4.5)
add_para(tf, "React 18", size=16, color=BLUE, bold=True, space_after=Pt(6))
add_para(tf, "A declarative JavaScript library for building user interfaces. Components describe what the UI looks like for a given state.", size=11, color=GRAY_700, space_after=Pt(8))

add_para(tf, "Component Tree:", size=12, color=BLACK, bold=True, space_after=Pt(4))
add_para(tf, "App\n├ ConnectionBar\n│ └ Connection tabs\n├ ConnectionModal\n├ Sidebar\n│ └ Schema tree\n├ QueryEditor\n│ └ SQL textarea\n├ DataGrid\n│ └ Results table\n└ TableDetail\n  └ Columns/Indexes/FKs", size=10, color=CODE_TEXT, font_name="Consolas", space_after=Pt(8))

add_para(tf, "7 components, 0 external UI libraries. Pure CSS styling with Apple-inspired design.", size=10, color=GRAY_600)

# State management
box = add_rounded_rect(slide, 4.8, 2.2, 4.0, 2.5, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 5.0, 2.3, 3.6, 2.3)
add_para(tf, "State Management", size=16, color=GREEN, bold=True, space_after=Pt(6))
add_para(tf, "useReducer — React's built-in alternative to Redux for complex state. No external library needed.", size=11, color=GRAY_700, space_after=Pt(6))
add_para(tf, "Actions:", size=12, color=BLACK, bold=True, space_after=Pt(4))
add_para(tf, "SET_CONNECTIONS  SET_ACTIVE\nSET_SCHEMA  SET_TABLE_DETAIL\nSET_QUERY_RESULT  SET_LOADING\nSET_ERROR  CLEAR_ERROR", size=10, color=ORANGE, font_name="Consolas")

# Vite
box = add_rounded_rect(slide, 4.8, 5.0, 4.0, 2.0, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 5.0, 5.1, 3.6, 1.8)
add_para(tf, "Vite 6", size=16, color=PURPLE, bold=True, space_after=Pt(6))
add_para(tf, "Next-generation frontend build tool. Uses native ES modules for instant HMR (Hot Module Replacement) in development.", size=11, color=GRAY_700, space_after=Pt(6))
add_bullet(tf, "Dev: proxy /api → localhost:8085", size=10, color=GRAY_700)
add_bullet(tf, "Build: optimized bundle → /dist", size=10, color=GRAY_700)
add_bullet(tf, "Embedded: copied into Spring Boot JAR", size=10, color=GRAY_700)

# Design system
box = add_rounded_rect(slide, 9.0, 2.2, 3.7, 4.8, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 9.2, 2.3, 3.3, 4.5)
add_para(tf, "Design System", size=16, color=ORANGE, bold=True, space_after=Pt(6))
add_para(tf, "Apple.com-inspired light theme:", size=11, color=GRAY_700, space_after=Pt(8))

design_items = [
    ("Background", "#f5f5f7"),
    ("Text", "#1d1d1f"),
    ("Accent", "#0071e3"),
    ("Borders", "0.5px rgba(0,0,0,.06)"),
    ("Corners", "10-20px radius"),
    ("Buttons", "Pill (980px radius)"),
    ("Header", "Frosted glass blur"),
    ("Font", "Inter / SF Pro"),
    ("Animations", "Spring curves"),
    ("Shadows", "Multi-layer subtle"),
]
for label, value in design_items:
    p = tf.add_paragraph()
    run1 = p.add_run()
    run1.text = f"{label}: "
    run1.font.size = Pt(10)
    run1.font.color.rgb = TEAL
    run1.font.bold = True
    run1.font.name = "Calibri"
    run2 = p.add_run()
    run2.text = value
    run2.font.size = Pt(10)
    run2.font.color.rgb = GRAY_700
    run2.font.name = "Consolas"
    p.space_after = Pt(3)

add_slide_number(slide, 19, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 20: TECHNOLOGY CHOICES — WHY
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "10 — TECHNOLOGY CHOICES")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "Why These Technologies?", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "Every choice has a reason — and a trade-off", font_size=16, color=GRAY_600)

choices = [
    ("Java 21", "Type safety, massive ecosystem, cross-platform JVM. Long-Term Support release — stable for years.", "Verbose compared to Python/Go. JVM startup time. Higher memory baseline.", BLUE),
    ("Spring Boot 3.3", "Auto-configuration, embedded Tomcat, massive community, production-proven. Convention over configuration.", "Heavyweight for simple apps. Large dependency tree. Steep learning curve.", GREEN),
    ("React 18", "Component-based UI, virtual DOM for performance, largest frontend ecosystem, strong job market.", "JSX learning curve. Needs build tooling. No built-in state management.", ORANGE),
    ("Vite 6", "Instant HMR, native ES modules, 10-100x faster than Webpack. First-class React support.", "Newer tool — smaller community than Webpack. Plugin ecosystem still growing.", PURPLE),
    ("HikariCP", "Fastest Java connection pool (benchmark-proven). Spring Boot's default. Minimal configuration.", "In-memory pool — connections lost on restart. No distributed caching.", TEAL),
    ("Raw JDBC (no ORM)", "Full control. DatabaseMetaData API for introspection. Works identically across all DB types.", "More boilerplate than JPA. Manual ResultSet mapping. No entity management.", BLUE),
]

for i, (tech, pros, cons, color) in enumerate(choices):
    col = i % 3
    row = i // 3
    x = 0.4 + col * 4.2
    y = 2.2 + row * 2.6

    box = add_rounded_rect(slide, x, y, 3.9, 2.3, BG, CARD_BORDER)
    tf = add_rich_text_box(slide, x + 0.15, y + 0.1, 3.6, 2.1)
    add_para(tf, tech, size=15, color=color, bold=True, space_after=Pt(6))
    p = tf.add_paragraph()
    run1 = p.add_run()
    run1.text = "✓ "
    run1.font.size = Pt(10)
    run1.font.color.rgb = GREEN
    run1.font.bold = True
    run2 = p.add_run()
    run2.text = pros
    run2.font.size = Pt(10)
    run2.font.color.rgb = GRAY_700
    run2.font.name = "Calibri"
    p.space_after = Pt(6)

    p2 = tf.add_paragraph()
    run3 = p2.add_run()
    run3.text = "✗ "
    run3.font.size = Pt(10)
    run3.font.color.rgb = RED
    run3.font.bold = True
    run4 = p2.add_run()
    run4.text = cons
    run4.font.size = Pt(10)
    run4.font.color.rgb = GRAY_600
    run4.font.name = "Calibri"
    p2.space_after = Pt(2)

add_slide_number(slide, 20, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 21: MORE TECHNOLOGY CHOICES
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "10 — TECHNOLOGY CHOICES")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "Build & Deployment Choices", font_size=40, color=BLACK, bold=True)

choices2 = [
    ("Maven + Maven Wrapper", "Mature, declarative build system. Wrapper means zero install — ./mvnw downloads Maven automatically.", "XML-heavy config. Slower than Gradle. Verbose pom.xml.", BLUE),
    ("frontend-maven-plugin", "Downloads Node/npm at build time. Builds React inside Maven lifecycle. No system Node install needed.", "Adds complexity to pom.xml. Slower first build (downloads Node).", GREEN),
    ("Single JAR Deployment", "One file to deploy. java -jar and done. Frontend embedded in classpath.", "Larger JAR (~45MB). Can't scale frontend/backend independently.", ORANGE),
    ("Docker Multi-Stage Build", "Reproducible builds. Works anywhere Docker runs. Smaller runtime image (JRE only).", "Requires Docker installed. Larger image than native binary.", PURPLE),
    ("Custom CSS (no library)", "Full control over design. No unused CSS bloat. Apple-quality aesthetics.", "More initial work. No pre-built components. Must handle cross-browser.", TEAL),
    ("useReducer (no Redux)", "Built into React. No extra dependency. Simple for this scale of app.", "No middleware. No dev tools. Would need Redux for larger apps.", BLUE),
]

for i, (tech, pros, cons, color) in enumerate(choices2):
    col = i % 3
    row = i // 3
    x = 0.4 + col * 4.2
    y = 1.9 + row * 2.6

    box = add_rounded_rect(slide, x, y, 3.9, 2.3, BG, CARD_BORDER)
    tf = add_rich_text_box(slide, x + 0.15, y + 0.1, 3.6, 2.1)
    add_para(tf, tech, size=14, color=color, bold=True, space_after=Pt(6))
    p = tf.add_paragraph()
    run1 = p.add_run()
    run1.text = "✓ "
    run1.font.size = Pt(10)
    run1.font.color.rgb = GREEN
    run1.font.bold = True
    run2 = p.add_run()
    run2.text = pros
    run2.font.size = Pt(10)
    run2.font.color.rgb = GRAY_700
    p.space_after = Pt(6)

    p2 = tf.add_paragraph()
    run3 = p2.add_run()
    run3.text = "✗ "
    run3.font.size = Pt(10)
    run3.font.color.rgb = RED
    run3.font.bold = True
    run4 = p2.add_run()
    run4.text = cons
    run4.font.size = Pt(10)
    run4.font.color.rgb = GRAY_600
    p2.space_after = Pt(2)

add_slide_number(slide, 21, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 22: LIVE DEMO / SCREENSHOTS
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "11 — DEMO")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "Live Demo", font_size=40, color=BLACK, bold=True)
add_text_box(slide, 0.6, 1.65, 12, 0.4, "Application Walkthrough", font_size=16, color=GRAY_600)

steps_demo = [
    ("1. Launch", "Run ./setup.sh — installs Java\nif needed, builds the JAR,\nlaunches at localhost:8085"),
    ("2. Connect", "Click '+ New Connection',\nselect SQLite, enter the\nsample.db file path"),
    ("3. Browse", "Sidebar shows schemas,\ntables (employees, departments,\nprojects) and views"),
    ("4. Inspect", "Click a table → Structure tab\nshows columns, types, PKs,\nindexes, foreign keys"),
    ("5. Query", "Switch to Query tab, type SQL:\nSELECT * FROM employees\nORDER BY salary DESC"),
    ("6. Results", "DataGrid shows rows with\ncolumn types, execution time,\nrow count. Export-ready."),
]

for i, (title, desc) in enumerate(steps_demo):
    col = i % 3
    row = i // 3
    x = 0.6 + col * 4.1
    y = 2.3 + row * 2.5

    box = add_rounded_rect(slide, x, y, 3.8, 2.1, BG, CARD_BORDER)
    tf = add_rich_text_box(slide, x + 0.2, y + 0.15, 3.4, 1.8)
    add_para(tf, title, size=15, color=BLUE, bold=True, space_after=Pt(8))
    add_para(tf, desc, size=12, color=GRAY_700, font_name="Calibri")

add_text_box(slide, 0.6, 7.0, 12, 0.4, "Insert screenshots here during presentation  —  or switch to live demo at http://localhost:8085", font_size=12, color=GRAY_500, alignment=PP_ALIGN.CENTER)

add_slide_number(slide, 22, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 23: DEPLOYMENT
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "12 — DEPLOYMENT")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "Deployment Options", font_size=40, color=BLACK, bold=True)

options = [
    ("Local (setup.sh)", "Zero-prerequisites installer.\nDetects OS, installs Java 21,\nbuilds JAR, creates sample DB,\nlaunches browser.", "Easiest for demo and\ndevelopment. Works on\nmacOS, Linux, Windows WSL.", BLUE, BLUE_LIGHT),
    ("Docker", "Multi-stage Dockerfile.\nBuild stage: JDK + Maven + Node.\nRuntime stage: JRE only.\ndocker run -p 8085:8085", "Reproducible builds.\nWorks on any machine\nwith Docker installed.", GREEN, GREEN_LIGHT),
    ("Render.com (Free)", "render.yaml included.\nPush to GitHub → auto-deploy.\nFree tier: 750 hours/month.\nHTTPS, custom domains.", "Free cloud hosting.\nSleeps after inactivity.\nFirst request ~30s cold start.", ORANGE, ORANGE_LIGHT),
    ("Railway.app (Free)", "Detects Dockerfile.\nAuto-builds and deploys.\nSet PORT=8085 env var.\nFree starter plan.", "Fast deployment.\nGenerous free tier.\nGood for student projects.", PURPLE, PURPLE_LIGHT),
]

for i, (title, desc, note, color, light) in enumerate(options):
    x = 0.4 + i * 3.15
    box = add_rounded_rect(slide, x, 2.0, 2.9, 5.0, light, color)
    tf = add_rich_text_box(slide, x + 0.15, 2.1, 2.6, 4.8)
    add_para(tf, title, size=14, color=color, bold=True, space_after=Pt(10))
    add_para(tf, desc, size=11, color=GRAY_700, font_name="Consolas", space_after=Pt(14))
    add_para(tf, "Why?", size=12, color=BLACK, bold=True, space_after=Pt(4))
    add_para(tf, note, size=11, color=GRAY_600)

add_slide_number(slide, 23, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 24: CONCLUSION & LEARNINGS
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)
add_section_tag(slide, "13 — CONCLUSION")
add_text_box(slide, 0.6, 1.0, 12, 0.7, "Key Learnings", font_size=40, color=BLACK, bold=True)

# Left column
box = add_rounded_rect(slide, 0.6, 1.9, 5.8, 5.2, BG, CARD_BORDER)
tf = add_rich_text_box(slide, 0.8, 2.0, 5.4, 5.0)
add_para(tf, "What We Built", size=16, color=BLUE, bold=True, space_after=Pt(8))
learnings = [
    "Full-stack application with Java backend and React frontend",
    "Multi-database support through JDBC abstraction layer",
    "Single-JAR deployment embedding both frontend and backend",
    "Zero-prerequisites installer (setup.sh installs everything)",
    "Apple-inspired UI design with custom CSS, no framework",
    "Connection pooling with HikariCP for performance",
    "REST API design following Spring Boot conventions",
    "Cross-database schema introspection via DatabaseMetaData",
]
for l in learnings:
    add_bullet(tf, l, size=12, color=GRAY_700)

add_para(tf, "", size=6, color=WHITE)
add_para(tf, "Technical Skills Demonstrated", size=16, color=GREEN, bold=True, space_after=Pt(8))
skills = [
    "Java 21 (records, switch expressions, sealed classes)",
    "Spring Boot (REST, DI, auto-config, error handling)",
    "React (hooks, useReducer, context API, components)",
    "CSS (custom properties, animations, responsive design)",
    "Maven (multi-module build, plugin configuration)",
    "Docker (multi-stage builds, containerization)",
    "SQL (DDL, DML, DQL across 5 database engines)",
]
for s in skills:
    add_bullet(tf, s, size=11, color=GRAY_700)

# Right column - Future scope
box = add_rounded_rect(slide, 6.7, 1.9, 6.0, 5.2, BG, CARD_BORDER)
tf2 = add_rich_text_box(slide, 6.9, 2.0, 5.6, 5.0)
add_para(tf2, "Future Scope", size=16, color=ORANGE, bold=True, space_after=Pt(8))
future = [
    ("SQL Syntax Highlighting", "CodeMirror or Monaco editor integration"),
    ("Query History", "Save and replay past queries per connection"),
    ("Data Export", "Export results as CSV, JSON, or Excel"),
    ("ER Diagrams", "Auto-generate entity-relationship diagrams"),
    ("Dark Mode Toggle", "Switch between light and dark themes"),
    ("Authentication", "User accounts, saved connections"),
    ("NoSQL Support", "MongoDB, Redis connection support"),
    ("Query Auto-Complete", "Suggest table/column names while typing"),
    ("Saved Connections", "Persist connections across restarts"),
    ("Performance Monitor", "Show slow query logs, execution plans"),
]
for title, desc in future:
    p = tf2.add_paragraph()
    run1 = p.add_run()
    run1.text = f"▸  {title}: "
    run1.font.size = Pt(11)
    run1.font.color.rgb = TEAL
    run1.font.bold = True
    run2 = p.add_run()
    run2.text = desc
    run2.font.size = Pt(11)
    run2.font.color.rgb = GRAY_700
    p.space_after = Pt(4)

add_slide_number(slide, 24, TOTAL_SLIDES)

# ════════════════════════════════════════════════════════════════
# SLIDE 25: THANK YOU
# ════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(prs.slide_layouts[6])
set_slide_bg(slide, WHITE)

slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.06)).fill.solid()
slide.shapes[-1].fill.fore_color.rgb = BLUE
slide.shapes[-1].line.fill.background()

add_text_box(slide, 0.6, 2.0, 12, 1.0, "Thank You", font_size=64, color=BLACK, bold=True, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 0.6, 3.2, 12, 0.6, "Questions?", font_size=28, color=BLUE, alignment=PP_ALIGN.CENTER)

slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(5.5), Inches(4.0), Inches(2.3), Pt(3)).fill.solid()
slide.shapes[-1].fill.fore_color.rgb = BLUE
slide.shapes[-1].line.fill.background()

add_text_box(slide, 0.6, 4.3, 12, 0.5, "DataLens — Universal Database Explorer", font_size=16, color=GRAY_600, alignment=PP_ALIGN.CENTER)
add_text_box(slide, 0.6, 4.8, 12, 0.5, "100% Open Source  ·  Single JAR  ·  5 Databases  ·  Zero Prerequisites", font_size=13, color=GRAY_500, alignment=PP_ALIGN.CENTER)

pills_y2 = 5.6
pill_labels2 = ["Java 21", "Spring Boot", "React 18", "HikariCP", "JDBC", "Vite 6", "Docker"]
x_pos2 = 2.5
for label in pill_labels2:
    w = len(label) * 0.11 + 0.4
    shape = add_rounded_rect(slide, x_pos2, pills_y2, w, 0.35, BG, GRAY_200)
    shape.text_frame.paragraphs[0].text = label
    shape.text_frame.paragraphs[0].font.size = Pt(10)
    shape.text_frame.paragraphs[0].font.color.rgb = GRAY_700
    shape.text_frame.paragraphs[0].font.name = "Consolas"
    shape.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
    x_pos2 += w + 0.12

add_slide_number(slide, 25, TOTAL_SLIDES)

# ── SAVE ──
script_dir = os.path.dirname(os.path.abspath(__file__))
output_dir = os.path.join(script_dir, "demo")
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "DataLens_Presentation.pptx")
prs.save(output_path)
print(f"Saved: {output_path}")
print(f"Total slides: {len(prs.slides)}")
