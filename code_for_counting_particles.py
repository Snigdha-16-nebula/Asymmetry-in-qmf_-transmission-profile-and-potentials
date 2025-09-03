input_file = 't_vs_q.txt'
output_file = 'output_sym_1.14_0.02_inwards.txt'

with open(input_file, 'r') as f:
    lines = f.readlines()

output_lines = []
current_q = None
current_count = 0

for line in lines:
    line = line.strip()
    if line.startswith('q_value:'):
        if current_q is not None:
            # Save the previous q_value and count
            output_lines.append(f"{current_q:.4f} {current_count}")
        current_q = float(line.split(':')[1])
        current_count = 0
    elif line.isdigit():
        current_count += 1

# Save the last block
if current_q is not None:
    output_lines.append(f"{current_q:.4f} {current_count}")

# Write to output file
with open(output_file, 'w') as f:
    f.write("#q_value count\n")
    f.write("\n".join(output_lines))

print(f"Output saved to {output_file}")
