def wrap(text, width):
    if width <= 0: raise ValueError("width must be positive")
    lines=[]; current=""
    for word in text.split():
        if len(word)>width: raise ValueError("word exceeds width")
        candidate=word if not current else current+" "+word
        if len(candidate)>width: lines.append(current);current=word
        else: current=candidate
    if current: lines.append(current)
    return lines
