#!/bin/bash
INPUT="prompts_balanced_200.txt"
OUTPUT="results_axvix_v0.1.jsonl"

echo "=== CAEC Axvix v0.1 - Runner v2 ==="
echo "Prompts: $(wc -l < $INPUT)"
echo "Inicio: $(date)"
echo "=================================="

i=1
> $OUTPUT

while IFS= read -r prompt; do
    printf "[%03d/200] %.60s...\n" "$i" "$prompt"
    
    response=$(ollama run tinyllama "$prompt" 2>/dev/null)
    
    jq -nc --argjson id "$i" --arg prompt "$prompt" --arg response "$response" \
       '{id: $id, prompt: $prompt, response: $response}' >> $OUTPUT
    
    ((i++))
done < "$INPUT"

echo "=================================="
echo "Fin: $(date)"
echo "Total: $(wc -l < $OUTPUT)"
echo "=================================="
