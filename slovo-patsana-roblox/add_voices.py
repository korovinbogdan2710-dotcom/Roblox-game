with open('src/ReplicatedStorage/Shared/Config.luau', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Insert new voice categories after line 405 (index 404)
new_voice_lines = [
\t'',
\t'Combat = {\n',
\t'\t\"Приём!\",\n',
\t'\t\"Ложись!\",\n',
\t'\t\"Не беги, пацан!\",\n',
\t'\t\"У меня есть ствол!\",\n',
\t'\t\"Сегодня тебе не повезло!\",\n',
\t'\t\"За наших!\",\n',
\t'\t\"На ножи!\",\n',
\t'},\n',
\t'Territory = {\n',
\t'\t\"Этот район наш!\",\n',
\t'\t\"Держим позицию!\",\n',
\t'\t\"Никто не пройдёт!\",\n',
\t'\t\"Территория под контролем!\",\n',
\t'\t\"Захватываем район!\",\n',
\t'\t\"Вон с нашей земли!\",\n',
\t'},\n',
\t'Robbery = {\n',
\t'\t\"Деньги на стол!\",\n',
\t'\t\"Кассу открывай!\",\n',
\t'\t\"Тихо, никто не умрёт!\",\n',
\t'\t\"Руки вверх!\",\n',
\t'\t\"Быстро, или будет хуже!\",\n',
\t'},\n',
\t'Death = {\n',
\t'\t\"Аааagh!\",\n',
\t'\t\"За наших...\",\n',
\t'\t\"Не забудьте...\",\n',
\t'\t\"Район останется нашим...\",\n',
\t'\t\"Вы ещё не победили...\",\n',
\t'},\n',
]

# Insert after line 405 (index 404 in 0-based)
lines = lines[:405] + new_voice_lines + lines[405:]

with open('src/ReplicatedStorage/Shared/Config.luau', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print('Voice categories inserted at line 405')
