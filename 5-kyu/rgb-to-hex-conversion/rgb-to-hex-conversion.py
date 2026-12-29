def rgb(r, g, b):
  clamp = lambda x: max(0, min(255, round(x)))
  return f"{clamp(r):02X}{clamp(g):02X}{clamp(b):02X}"
​