import uuid


def generate_uuid():
  unique_id = uuid.uuid4()
  print("\n============================")
  print("Generate Unique Identifiers:")
  print(f"Generated UUID: {unique_id}")
  print("============================")


if __name__ == "__main__":
  generate_uuid()
