#!/usr/bin/env python3
"""
Генератор для добавления align="right" в ячейки <td> HTML таблицы.
"""

import re


def add_align_right(html_table, cells_to_align):
    """
    Добавляет align="right" в указанные ячейки <td>.
    
    Args:
        html_table (str): HTML код таблицы
        cells_to_align (list of tuple): Список кортежей (tbody_index, row_index, cell_index)
                                        где нужно добавить align="right"
                                        section_index: 0 = thead, 1 = tbody, 2 = tfoot
    
    Returns:
        str: Модифицированный HTML код таблицы
    """
    # Разбираем таблицу на секции
    sections = ['thead', 'tbody', 'tfoot']
    
    result = html_table
    
    for section_idx, row_idx, cell_idx in cells_to_align:
        section_name = sections[section_idx]
        
        # Находим нужную секцию
        section_pattern = f'<{section_name}>.*?</{section_name}>'
        section_match = re.search(section_pattern, result, re.DOTALL | re.IGNORECASE)
        
        if section_match:
            section_content = section_match.group(0)
            
            # Находим все строки в секции
            row_pattern = r'<tr>.*?</tr>'
            rows = re.findall(row_pattern, section_content, re.DOTALL | re.IGNORECASE)
            
            if row_idx < len(rows):
                row_content = rows[row_idx]
                
                # Находим все ячейки <td> в строке
                td_pattern = r'<td[^>]*>.*?</td>'
                tds = re.findall(td_pattern, row_content, re.DOTALL | re.IGNORECASE)
                
                if cell_idx < len(tds):
                    old_td = tds[cell_idx]
                    
                    # Проверяем, есть ли уже align атрибут
                    if 'align=' not in old_td.lower():
                        # Добавляем align="right" после <td
                        new_td = re.sub(r'<td', '<td align="right"', old_td, count=1, flags=re.IGNORECASE)
                        
                        # Заменяем в общем результате
                        result = result.replace(old_td, new_td, 1)
                        print(f"Добавлено align=\"right\" в секцию {section_name}, строка {row_idx}, ячейка {cell_idx}")
                    else:
                        print(f"Ячейка уже имеет align атрибут: секция {section_name}, строка {row_idx}, ячейка {cell_idx}")
                else:
                    print(f"Ошибка: ячейка {cell_idx} не найдена в строке {row_idx} секции {section_name}")
            else:
                print(f"Ошибка: строка {row_idx} не найдена в секции {section_name}")
        else:
            print(f"Ошибка: секция {section_name} не найдена")
    
    return result


def parse_cell_notation(notation):
    """
    Парсит нотацию ячейки в формате "section:row:cell"
    Например: "tbody:0:1" или "1:0:1" (где 1 = tbody)
    
    Returns:
        tuple: (section_index, row_index, cell_index)
    """
    parts = notation.split(':')
    
    if len(parts) != 3:
        raise ValueError(f"Неверный формат нотации: {notation}. Ожидалось format 'section:row:cell'")
    
    section = parts[0]
    row = int(parts[1])
    cell = int(parts[2])
    
    # Определяем индекс секции
    if section.isdigit():
        section_idx = int(section)
    elif section.lower() == 'thead':
        section_idx = 0
    elif section.lower() == 'tbody':
        section_idx = 1
    elif section.lower() == 'tfoot':
        section_idx = 2
    else:
        raise ValueError(f"Неверное название секции: {section}")
    
    return (section_idx, row, cell)


def main():
    print("=" * 60)
    print("Генератор добавления align=\"right\" в ячейки таблицы")
    print("=" * 60)
    print()
    print("Формат ввода ячеек: section:row:cell")
    print("  section: thead (0), tbody (1), tfoot (2)")
    print("  row: номер строки (начиная с 0)")
    print("  cell: номер ячейки (начиная с 0)")
    print()
    print("Примеры:")
    print("  tbody:0:1  - вторая ячейка в первой строке tbody")
    print("  1:0:2      - третья ячейка в первой строке tbody")
    print("  tfoot:0:0  - первая ячейка в tfoot")
    print()
    print("Введите несколько ячеек через запятую, например: tbody:0:1, tbody:0:2, tfoot:0:0")
    print()
    
    # Ввод HTML таблицы
    print("Вставьте HTML код таблицы (нажмите Enter дважды для завершения):")
    html_lines = []
    empty_line_count = 0
    while True:
        try:
            line = input()
            if line == '':
                empty_line_count += 1
                if empty_line_count >= 1 and html_lines:
                    break
            else:
                empty_line_count = 0
            html_lines.append(line)
        except EOFError:
            break
    
    html_table = '\n'.join(html_lines).strip()
    
    if not html_table:
        print("Ошибка: таблица не введена")
        return
    
    # Ввод ячеек для выравнивания
    print("\nВведите ячейки для выравнивания по правому краю:")
    cells_input = input("> ").strip()
    
    if not cells_input:
        print("Ошибка: не указаны ячейки")
        return
    
    # Парсим ввод ячеек
    cells_notations = [c.strip() for c in cells_input.split(',')]
    cells_to_align = []
    
    for notation in cells_notations:
        try:
            cells_to_align.append(parse_cell_notation(notation))
        except ValueError as e:
            print(f"Ошибка парсинга '{notation}': {e}")
            return
    
    # Генерируем результат
    print("\n" + "=" * 60)
    print("Результат:")
    print("=" * 60)
    
    result = add_align_right(html_table, cells_to_align)
    print(result)
    
    # Сохраняем в файл
    save_file = input("\nСохранить в файл? (y/n): ").strip().lower()
    if save_file == 'y':
        filename = input("Введите имя файла (по умолчанию output.html): ").strip()
        if not filename:
            filename = 'output.html'
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f"Файл сохранён: {filename}")


if __name__ == '__main__':
    main()
