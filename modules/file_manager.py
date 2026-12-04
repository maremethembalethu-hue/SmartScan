def save_text(text, path):
    #Write text to the given file path 
    with open(path, "w", encoding="utf-8") as file:
        file.write(text)
