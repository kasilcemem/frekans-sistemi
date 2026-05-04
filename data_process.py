import json

# Örnek veri: Bir sistemdeki sinyal frekansları
data = [10, 12, 10, 15, 20, 18, 25, 30, 28]

def analyze_frequency(values):
    results = []
    for i in range(1, len(values)):
        # Gecikmeli fark analizi (Bir önceki frekans ile fark)
        delay_diff = values[i] - values[i-1]
        results.append({
            "point": i,
            "value": values[i],
            "diff": delay_diff
        })
    return results

if __name__ == "__main__":
    analysis = analyze_frequency(data)
    with open("results.json", "w") as f:
        json.dump(analysis, f)
