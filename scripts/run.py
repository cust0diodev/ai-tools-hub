import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parents[1]))
from hub import Tool, Central
print(Central([Tool("radar"), Tool("emails", stale=True)]).scoreboard())
