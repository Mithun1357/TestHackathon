import sys
sys.path.append("c:/Users/Admin/Downloads/Fake-Product-Review-Detection-main (3)/Fake-Product-Review-Detection-main/Backend/app")
from analyzer import analyze_review_authenticity

test_cases = [
    "This is an amazing product, I love it so much! Great quality, highly recommend.",
    "Terrible product, broke after one day of use. Do not buy this garbage.",
    "It's okay, does the job. Nothing special but not bad either."
]

for text in test_cases:
    res = analyze_review_authenticity(b"dummy image data", text)
    print(f"Input: {text}")
    print(f"Result: {res}")
    print("-" * 50)
