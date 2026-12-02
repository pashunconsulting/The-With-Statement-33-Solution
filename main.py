def process_line (line):
  parts = line.split (',')
  single_result = {
      'year': int (parts [0]),
      'discipline': parts [1].strip (),
      'country': parts [2].strip (),
      'medal_type': parts [3].strip (),
      'number_of_medals': int (parts [4])
  }
  return single_result

input_file = open ('clean_data/results.txt')
lines = input_file.readlines ()
input_file.close ()

results = []
for line in lines:
  results.append (
    process_line (line)
  )

import json
with open ('clean_data/results.json', 'w') as json_file:
  json.dump (results, json_file, indent=4)

with open ('clean_data/results.json') as file:
  lines = file.readlines ()

print (len(lines), 'lines found')
