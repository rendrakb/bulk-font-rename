import os
from fontTools.ttLib import TTFont

font_folder = r"D:\DIR" 
output_folder = r"D:\DIR\RENAMED"

if not os.path.exists(output_folder):
    os.makedirs(output_folder)

for filename in os.listdir(font_folder):
    if filename.endswith((".ttf", ".otf")):
        try:
            path = os.path.join(font_folder, filename)
            font = TTFont(path)
            
            for record in font['name'].names:
                current_name = record.toUnicode()
                new_name = current_name.replace("TO REMOVE 1", "").replace("TO REMOVE 2", "")
                if new_name != current_name:
                    record.string = new_name.encode('utf-16-be')
            
            font.save(os.path.join(output_folder, filename))
            font.close()
            print(f"Processed: {filename}")
        except Exception as e:
            print(f"Failed to process {filename}: {e}")