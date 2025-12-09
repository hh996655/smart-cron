import re

# Read the HTML file
with open('cron-generator.html', 'r', encoding='utf-8') as f:
    content = f.read()

print("Verifying cron-generator.html structure...")

# Check for basic HTML structure
if re.search(r'<!DOCTYPE html>', content):
    print("OK: HTML5 doctype found")
else:
    print("ERROR: HTML5 doctype missing")

if re.search(r'<html.*lang="zh-CN".*>', content):
    print("OK: Chinese language attribute found")
else:
    print("ERROR: Chinese language attribute missing")

# Check for required sections
sections = [
    ('header', '<div class="header">'),
    ('main-content', '<div class="main-content">'),
    ('control-panel', '<div class="control-panel">'),
    ('preview-panel', '<div class="preview-panel">'),
    ('cron-display', '<div class="cron-display" id="cronDisplay">'),
    ('exec-times', '<div class="exec-times" id="execTimes">'),
    ('parse-section', '<div class="section parse-section">'),
    ('template-buttons', '<div class="template-buttons">')
]

for section_name, section_tag in sections:
    if section_tag in content:
        print(f"OK: {section_name} section found")
    else:
        print(f"ERROR: {section_name} section missing")

# Check for JavaScript functions
js_functions = [
    'initCheckboxGrids',
    'createCheckboxGrid',
    'initEventListeners',
    'updateModeDisplay',
    'generateCron',
    'getFieldValue',
    'updateCron',
    'parseCron',
    'parseField',
    'updateExecTimes',
    'calculateNextTimes',
    'matchesTime',
    'matchesField',
    'matchesWeek',
    'displayExecTimes',
    'showError',
    'applyTemplate'
]

print("\nVerifying JavaScript functions...")
for func in js_functions:
    if f"function {func}(" in content:
        print(f"OK: {func} function found")
    else:
        print(f"ERROR: {func} function missing")

# Check for template definitions
print("\nVerifying template definitions...")
templates = ['everyMinute', 'everyHour', 'everyDay9', 'everyWeekday1030', 'everyMonth1', 'every5Minutes']
for template in templates:
    if f"{template}:" in content:
        print(f"OK: {template} template found")
    else:
        print(f"ERROR: {template} template missing")

print("\nHTML structure verification complete!")
