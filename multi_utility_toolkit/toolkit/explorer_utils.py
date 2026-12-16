import importlib


def explore_module():
  print("\n============================")
  print("Explore Module Attributes:")
  mod_name = input(
      "Enter module name to explore (e.g., math, random, toolkit.math_utils): "
  ).strip()
  try:
    module = importlib.import_module(mod_name)
    attributes = dir(module)
    print(f"Available Attributes in {mod_name} module:")
    print(attributes)
  except ModuleNotFoundError:
    print(f"Module '{mod_name}' not found. Check the name and try again.")
  except Exception as e:
    print(f"Error exploring module: {e}")
  print("============================")


if __name__ == "__main__":
  explore_module()
