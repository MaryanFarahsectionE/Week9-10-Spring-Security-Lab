with open('src/main/resources/templates/Fighters.html', 'r', encoding='utf-8') as f:
    content = f.read()
content = content.replace('@{/fighters/', '@{/fighters')
content = content.replace('@{/fighters/list}', '@{/fighters}')
with open('src/main/resources/templates/Fighters.html', 'w', encoding='utf-8') as f:
    f.write(content)
print('done')
