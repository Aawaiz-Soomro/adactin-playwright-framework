# Builds docs/Project_Documentation.docx (black and white text, images in colour).
# Run: python docs/build_docs.py
import os
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor, Cm

HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, 'screenshots')
BLACK = RGBColor(0, 0, 0)
FONT = 'Times New Roman'

doc = Document()

# ---------- page setup ----------
for s in doc.sections:
    s.top_margin = s.bottom_margin = Inches(1)
    s.left_margin = s.right_margin = Inches(1)

# ---------- styles: everything black ----------
def set_font(style, size, bold=False, italic=False):
    style.font.name = FONT
    rf = style.element.rPr.rFonts
    for a in ['w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme']:
        rf.attrib.pop(qn(a), None)
    for a in ['w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs']:
        rf.set(qn(a), FONT)
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.italic = italic
    style.font.color.rgb = BLACK

normal = doc.styles['Normal']
set_font(normal, 12)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.15
for name, size in [('Title', 26), ('Heading 1', 16), ('Heading 2', 13), ('Heading 3', 12)]:
    st = doc.styles[name]
    set_font(st, size, bold=True)
    st.paragraph_format.space_before = Pt(18 if name == 'Heading 1' else 10)
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.keep_with_next = True
# remove the blue line under the Title style
title_pPr = doc.styles['Title'].element.get_or_add_pPr()
for b in title_pPr.findall(qn('w:pBdr')):
    title_pPr.remove(b)
for name in ['List Bullet', 'List Number', 'Caption']:
    set_font(doc.styles[name], 12 if name != 'Caption' else 10, italic=(name == 'Caption'))

# ---------- helpers ----------
def para(text='', bold=False, italic=False, size=None, align=None, after=None):
    p = doc.add_paragraph()
    if text:
        r = p.add_run(text); r.bold = bold; r.italic = italic
        if size: r.font.size = Pt(size)
    if align is not None: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p

def bullet(text, lead=None):
    p = doc.add_paragraph(style='List Bullet')
    if lead:
        p.add_run(lead + ': ').bold = True
    p.add_run(text)
    return p

def code(text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.8)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run(text); r.font.name = 'Courier New'; r.font.size = Pt(9.5)
    r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Courier New')
    return p

def field(paragraph, instr):
    r = paragraph.add_run()
    for tag, extra in [('begin', None), ('instr', instr), ('separate', None), ('end', None)]:
        if tag == 'instr':
            el = OxmlElement('w:instrText'); el.set(qn('xml:space'), 'preserve'); el.text = extra
        else:
            el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), tag)
        r._r.append(el)

def table(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for c, h in zip(t.rows[0].cells, headers):
        c.text = ''
        c.paragraphs[0].add_run(h).bold = True
    for row in rows:
        cells = t.add_row().cells
        for c, v in zip(cells, row):
            c.text = str(v)
    for row in t.rows:
        for i, c in enumerate(row.cells):
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(2)
                for r in p.runs: r.font.size = Pt(10.5)
            if widths: c.width = Inches(widths[i])
    # repeat header row on each page
    trPr = t.rows[0]._tr.get_or_add_trPr()
    h = OxmlElement('w:tblHeader'); h.set(qn('w:val'), 'true'); trPr.append(h)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

fig_no = [0]
def figure(filename, caption, width=6.3):
    path = os.path.join(HERE, filename) if os.path.exists(os.path.join(HERE, filename)) else os.path.join(SHOTS, filename)
    if not os.path.exists(path):
        return
    doc.add_picture(path, width=Inches(width))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.paragraphs[-1].paragraph_format.keep_with_next = True
    fig_no[0] += 1
    doc.paragraphs[-1].paragraph_format.space_after = Pt(12)

def page_break():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# ---------- footer page numbers ----------
fp = doc.sections[0].footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fp.add_run('Page ')
field(fp, 'PAGE')
doc.sections[0].different_first_page_header_footer = True

# ---------- cover page ----------
for _ in range(4): para()
para('Software Testing', bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER)
para('Project Report', size=14, align=WD_ALIGN_PARAGRAPH.CENTER, after=30)
para('Automation Framework using Playwright with JavaScript', bold=True, size=22, align=WD_ALIGN_PARAGRAPH.CENTER, after=6)
para('UI and API Testing of the Adactin Hotel Application', size=14, align=WD_ALIGN_PARAGRAPH.CENTER, after=60)
for label, value in [('Submitted by', 'Aawaiz'), ('Roll No', '22I-0845'),
                     ('Submitted to', 'Haris Irfan'), ('Date', '28 November 2026')]:
    p = para(align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
    p.add_run(f'{label}:  ').bold = True
    p.add_run(value)
page_break()

# ---------- 1 ----------
doc.add_heading('1. Introduction', 1)
para('The goal of this project was to build a test automation framework with Playwright and JavaScript '
     'that tests both the user interface and the API of a web application, and then runs those tests '
     'automatically through Docker and Jenkins.')
para('I chose the Adactin Hotel application for the UI tests because it has a clear booking flow '
     '(login, search, select hotel, book) with validation messages on every page. For the API tests I '
     'used the Users REST API from the course manual, which supports GET, POST, PATCH, PUT and DELETE.')
para('The framework has 20 test cases in total: 12 UI tests and 8 API tests.')

# ---------- 2 ----------
doc.add_heading('2. Applications Under Test', 1)
table(['Application', 'URL', 'What is tested'], [
    ('Adactin Hotel App', 'https://adactinhotelapp.com/', 'Login, Search Hotel, Select Hotel, Book Hotel, menu navigation, Logout'),
    ('Users REST API', 'https://api-testing-postman.vercel.app/api/v1/', 'Get users, register, login, update (PATCH and PUT), delete'),
], widths=[1.4, 2.4, 2.7])

# ---------- 3 ----------
doc.add_heading('3. Tools and Technologies', 1)
table(['Tool', 'Version', 'Used for'], [
    ('Node.js', '26', 'Runs the tests'),
    ('Playwright Test', '1.65.0', 'Browser automation, API requests, test runner'),
    ('Allure (allure-playwright)', '3.15 / CLI 2.46', 'Test report'),
    ('Ajv', '8.20', 'JSON schema validation of API responses'),
    ('Docker Desktop', '4.100', 'Runs the tests in a container'),
    ('Jenkins', '2.580', 'CI/CD pipeline'),
    ('Git and GitHub', '2.52', 'Source code repository'),
], widths=[2.0, 1.4, 3.1])

# ---------- 4 ----------
doc.add_heading('4. Framework Architecture', 1)
para('The diagram below shows how the parts of the framework connect. A test script reads its data from a JSON '
     'file and calls methods on page objects. The page objects talk to the browser through Playwright. '
     'Hooks run before and after each test, and the results go to the Allure report. In CI, Jenkins pulls '
     'the code from GitHub and runs the same tests inside a Docker container.')
figure('architecture.png', 'Framework architecture')
para('Each layer has one job:')
bullet('the test scripts. They describe what to test and what result to expect.', 'Tests (tests/)')
bullet('input values and expected messages, kept out of the code.', 'Test data (testdata/)')
bullet('one class per page, holding its locators and the actions done on it.', 'Page objects (pages/)')
bullet('setup and cleanup that runs around each test.', 'Hooks (fixtures/)')
bullet('helper functions shared by everything else.', 'Utilities (utilities/)')

# ---------- 5 ----------
doc.add_heading('5. Project Structure', 1)
table(['Folder / File', 'Contents'], [
    ('pages/', 'BasePage, LoginPage, SearchHotelPage, SelectHotelPage, BookHotelPage, ChangePasswordPage'),
    ('fixtures/testSetup.js', 'Hooks: open the website before each test, screenshots after each test'),
    ('utilities/', 'screenshot.js, waits.js, logger.js, apiHelper.js'),
    ('testdata/', 'loginData.json, searchData.json, bookingData.json, apiData.json, userSchema.json'),
    ('tests/ui/', 'login, searchHotel, selectHotel, bookHotel and navigation test files'),
    ('tests/api/', 'users.api.spec.js'),
    ('playwright.config.js', 'Timeouts, retries, reporters, screenshot/video/trace settings'),
    ('Dockerfile, .dockerignore', 'Docker image definition'),
    ('Jenkinsfile', 'Declarative Jenkins pipeline'),
    ('README.md', 'Setup and run instructions'),
], widths=[2.0, 4.5])

# ---------- 6 ----------
doc.add_heading('6. Framework Components', 1)

doc.add_heading('6.1 Page Object Model', 2)
para('Every page of the application has its own class. The constructor stores the locators, and the '
     'methods perform actions on the page. A test never uses a locator directly, so if the website changes '
     'an element, only the page class needs to be updated. Shared methods such as navigate, logout and '
     'alert handling are in BasePage, and the other page classes extend it.')
code("class LoginPage extends BasePage {\n"
     "  constructor(page) {\n"
     "    super(page);\n"
     "    this.username = page.locator('#username');\n"
     "    this.password = page.locator('#password');\n"
     "    this.loginButton = page.locator('#login');\n"
     "  }\n"
     "  async login(username, password) {\n"
     "    await this.username.fill(username);\n"
     "    await this.password.fill(password);\n"
     "    await this.loginButton.click();\n"
     "  }\n"
     "}")

doc.add_heading('6.2 Data-Driven Testing', 2)
para('All test data is stored in JSON files inside testdata/. The tests import these files instead of '
     'hardcoding values. When a file holds a list, the test loops over it with forEach, so one test script '
     'runs once for every entry. TC02 and TC03 come from the same script running over two sets of invalid '
     'login details.')
code('"invalidUsers": [\n'
     '  { "case": "wrong password", "username": "haristester01", "password": "wrongPass123" },\n'
     '  { "case": "wrong username", "username": "notARealUser999", "password": "haristester01" }\n'
     ']')

doc.add_heading('6.3 Hooks', 2)
table(['Hook', 'Where', 'What it does'], [
    ('Auto fixture (before each test)', 'fixtures/testSetup.js', 'Opens the Adactin website and logs the test start'),
    ('afterEach', 'fixtures/testSetup.js', 'Attaches a final screenshot, plus a failure screenshot if the test failed'),
    ('beforeEach', 'search, select and navigation tests', 'Logs in so each test starts on the right page'),
    ('beforeAll / afterAll', 'tests/api/users.api.spec.js', 'Creates and closes the shared API request context'),
], widths=[1.9, 2.0, 2.6])

doc.add_heading('6.4 Utilities and Common Methods', 2)
table(['File / Method', 'Purpose'], [
    ('screenshot.js: attachStepScreenshot', 'Adds a screenshot to the report during a test step'),
    ('screenshot.js: attachScreenshotAfterEach', 'Final and failure screenshots, called from the afterEach hook'),
    ('waits.js', 'Explicit waits: waitForPageLoad, waitForVisible, waitForUrl'),
    ('logger.js', 'Prints timestamped log lines, which also appear in the report'),
    ('apiHelper.js', 'validateSchema (JSON schema check) and timedRequest (response time)'),
    ('BasePage: navigate, logout', 'Navigation and logout, used by every page'),
    ('BasePage: acceptNextAlert', 'Accepts the next JavaScript alert or confirm popup'),
], widths=[2.6, 3.9])
para('Playwright also waits automatically for an element to be ready before every click or fill, which '
     'works as the implicit wait.')

doc.add_heading('6.5 API Testing', 2)
para('The API tests use Playwright\'s built-in request fixture, so no extra HTTP library is needed. '
     'Endpoints, payloads and expected status codes are stored in apiData.json. The checks cover:')
bullet('status codes (200 and 201)')
bullet('response body fields, for example that the returned username matches')
bullet('the response against a JSON schema (userSchema.json), using Ajv')
bullet('the content-type response header')
bullet('response time, which must stay under the limit set in apiData.json')
para('Tests TC16 to TC20 run in order inside test.describe.serial. They register a new user, log in, '
     'update the user with PATCH, replace the user with PUT and finally delete it, so no test data is left '
     'behind.')

doc.add_heading('6.6 Reporting', 2)
para('Three reporters are set in playwright.config.js: list (console), the Playwright HTML report and '
     'Allure. The Allure report shows the test summary, pass/fail result of each test, every test.step '
     'with a screenshot, failure screenshots, execution time and the console logs. Video and trace files '
     'are kept for failed tests.')

# ---------- 7 ----------
doc.add_heading('7. Test Cases', 1)
table(['ID', 'Module', 'Test Scenario', 'Expected Result', 'Result'], [
    ('TC01', 'Login', 'Login with a valid user', 'Welcome message is shown', 'Pass'),
    ('TC02', 'Login', 'Login with a wrong password', '"Invalid Login details" error', 'Pass'),
    ('TC03', 'Login', 'Login with a wrong username', '"Invalid Login details" error', 'Pass'),
    ('TC04', 'Login', 'Login with an empty username', '"Enter Username" message', 'Pass'),
    ('TC05', 'Search Hotel', 'Search with valid data', 'Select Hotel page opens', 'Pass'),
    ('TC06', 'Search Hotel', 'Search without a location', '"Please Select a Location"', 'Pass'),
    ('TC07', 'Search Hotel', 'Check-out date before check-in date', 'Check-out date error', 'Pass'),
    ('TC08', 'Select Hotel', 'Continue without selecting a hotel', '"Please Select a Hotel"', 'Pass'),
    ('TC09', 'Select Hotel', 'Select a hotel and continue', 'Book A Hotel page opens', 'Pass'),
    ('TC10', 'Book Hotel', 'Click Book Now with an empty form', 'First name, last name and address errors', 'Pass'),
    ('TC11', 'Navigation', 'Open Change Password from the menu', 'Change Password page opens', 'Pass'),
    ('TC12', 'Logout', 'Log out of the application', 'Logged-out message is shown', 'Pass'),
    ('TC13', 'API GET', 'Get all users', '200, JSON header, time within limit, schema valid', 'Pass'),
    ('TC14', 'API GET', 'Get a user by username', '200, username matches', 'Pass'),
    ('TC15', 'API GET', 'Get a username that does not exist', '200 with data = null', 'Pass'),
    ('TC16', 'API POST', 'Register a new user', '201, user created', 'Pass'),
    ('TC17', 'API POST', 'Log in as the new user', '200', 'Pass'),
    ('TC18', 'API PATCH', 'Update the full name', '200, name updated', 'Pass'),
    ('TC19', 'API PUT', 'Replace the account details', '200, name replaced', 'Pass'),
    ('TC20', 'API DELETE', 'Delete the account', '200', 'Pass'),
], widths=[0.55, 1.05, 2.0, 2.3, 0.6])

# ---------- 8 ----------
doc.add_heading('8. CI/CD Pipeline', 1)
doc.add_heading('8.1 Docker', 2)
para('The Dockerfile starts from the official Playwright image (mcr.microsoft.com/playwright:v1.65.0-noble), '
     'which already contains the browsers and their system libraries. The image tag matches the Playwright '
     'version in package.json. It installs the packages with npm ci, copies the project, and runs '
     'npx playwright test when the container starts.')
doc.add_heading('8.2 Jenkins', 2)
para('The pipeline is written as a declarative Jenkinsfile and is set up in Jenkins as a "Pipeline script '
     'from SCM" job that reads the Jenkinsfile from the GitHub repository. It polls GitHub every 5 minutes '
     '(pollSCM), so a new push starts a build automatically. It can also be started with Build Now.')
table(['Stage', 'What happens'], [
    ('Checkout', 'Pulls the latest code from GitHub'),
    ('Build Docker Image', 'docker build -t adactin-playwright .'),
    ('Run UI + API Tests in Docker', 'docker run starts the container and runs all 20 tests'),
    ('Copy Results from Container', 'docker cp copies allure-results, the HTML report and screenshots out; the container log is saved'),
    ('Generate Allure Report', 'npx allure generate builds the report from the results'),
    ('Post (always)', 'Publishes the Allure and Playwright reports, archives screenshots, videos and the log, removes the container'),
], widths=[2.1, 4.4])

# ---------- 9 ----------
doc.add_heading('9. How to Run', 1)
table(['Command', 'Purpose'], [
    ('npm install', 'Install the project packages'),
    ('npx playwright install chromium', 'Download the browser'),
    ('npx playwright test', 'Run all 20 tests'),
    ('npx playwright test tests/ui/login.spec.js --headed', 'Run one file with the browser visible'),
    ('npx allure generate allure-results --clean -o allure-report', 'Build the Allure report'),
    ('npx allure open allure-report', 'Open the Allure report'),
    ('docker build -t adactin-playwright .', 'Build the Docker image'),
    ('docker run adactin-playwright', 'Run the tests in a container'),
], widths=[3.6, 2.9])

# ---------- 10 ----------
doc.add_heading('10. Results', 1)
table(['Run', 'Tests', 'Passed', 'Failed', 'Time'], [
    ('Local (Windows, Chromium)', '20', '20', '0', '1.2 min'),
    ('Docker container', '20', '20', '0', '31 s'),
    ('Jenkins build #1 (Docker)', '20', '20', '0', '29 s'),
], widths=[2.6, 0.8, 0.8, 0.8, 1.5])
para('In the Docker run, TC13 failed on its first attempt because the public API returned a server error '
     'page instead of JSON. It passed on the automatic retry (retries is set to 1 in the config).')

doc.add_heading('10.1 Allure Report', 2)
figure('01_allure_overview.png', 'Allure report overview: 20 of 20 tests passed')
figure('02_allure_test_steps_screenshots.png', 'Test detail in Allure: steps, screenshot attachments and timings')
figure('03_allure_graphs.png', 'Allure graphs: status, severity and duration')
figure('04_allure_timeline.png', 'Allure timeline of the test run')
doc.add_heading('10.2 Playwright HTML Report', 2)
figure('05_playwright_html_report.png', 'Playwright HTML report', width=5.5)
doc.add_heading('10.3 Docker and Jenkins', 2)
figure('10_docker_run_tests_in_container.png', 'Tests running inside the Docker container')
figure('06_jenkins_pipeline_stage_view.png', 'Jenkins job page: successful build, report links and archived artifacts')
figure('07_jenkins_build_success_reports_artifacts.png', 'Jenkins build #1 details')
figure('08_jenkins_console_20_passed.png', 'Jenkins console output: 20 passed, Finished: SUCCESS')

out = os.path.join(HERE, 'Project_Documentation.docx')
doc.save(out)
print('saved', out, 'figures:', fig_no[0])
