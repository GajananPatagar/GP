from modules.nl_plc import NLPLCCompiler

c = NLPLCCompiler()
p = c.compile("turn on motor")

print(p.to_structured_text())
