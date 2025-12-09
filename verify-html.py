import re

# Read the HTML file
with open('cron-generator.html', 'r', encoding='utf-8') as f:
    content = f.read()

print("Verifying cron-generator.html structure...")

# Check for basic HTML structure
if re.search(r'<!DOCTYPE html>', content):
    print("✓ HTML5 doctype found")
else:
    print("✗ HTML5 doctype missing")

if re.search(r'<html.*lang="zh-CN".*>', content):
    print("✓ Chinese language attribute found")
else:
    print("✗ Chinese language attribute missing")

# Check for required sections
sections = {
    'header': r'<div class="header">',
    'main-content': r'<div class="main-content">',
    'control-panel': r'<div class="control-panel">',
    'preview-panel': r'<div class="preview-panel">',
    'cron-display': r'<div class="cron-display" id="cronDisplay">',
    'exec-times': r'<div class="exec-times" id="execTimes">',
    'parse-section': r'<div class="section parse-section">',
    'template-buttons': r'<div class="template-buttons">'
}

for section, pattern in sections.items():
    if re.search(pattern, content):
        print(f"✓ {section} section found")
    else:
        print(f"✗ {section} section missing")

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
    if re.search(rf'function {func}\(', content):
        print(f"✓ {func} function found")
    else:
        print(f"✗ {func} function missing")

# Check for template definitions
print("\nVerifying template definitions...")
templates = ['everyMinute', 'everyHour', 'everyDay9', 'everyWeekday1030', 'everyMonth1', 'every5Minutes']
for template in templates:
    if re.search(rf'{template}:', content):
        print(f"✓ {template} template found")
    else:
        print(f"✗ {template} template missing")

print("\nHTML structure verification complete!")
