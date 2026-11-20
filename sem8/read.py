records = []

with open("gene.fna", "r") as file:
	for line in file:
		line = line.strip()

		if line.startswith(">"):
			record = {
				"metadate": line[1:],
				"data": ""
			}

			records.append(record)
		else:
			records[-1]["data"] += line
print(records)
