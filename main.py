# task 1
def get_sum(a: int, b: int) -> int:
  return a + b

# task 2
def count_capital_letters(string: str) -> int:
  upper_char_count = 0
  for char in string:
    if char.isupper():
      upper_char_count += 1
  return upper_char_count

# task 3
def decode_string(string: str) -> str:
  lower_string = string.lower()
  result = ''
  for char in lower_string:
    if lower_string.count(char) > 1:
      result += ')'
    else:
      result += '('
  return result

# task 4
def get_odd_count(string: str) -> int:
  count_odd_num = 0
  for num in string:
    if int(num) % 2 == 0 and int(num) != 0:
      count_odd_num += 1
  return count_odd_num

# task 5
def check_access(keycard, fingerprint, alarm, daylight):
  if alarm: return False
  return (keycard and daylight) or fingerprint