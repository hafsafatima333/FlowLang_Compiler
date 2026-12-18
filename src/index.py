from .lexer import generate_tokens
from pprint import pprint

def main():
  with open("examples/program.flow" , "r") as file:
    source_code = file.read()

  tokens = generate_tokens(source_code)
  pprint(tokens, indent=4, sort_dicts = False)

if __name__ == "__main__":
  main()