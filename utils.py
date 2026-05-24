import re


# Extract Score from AI Feedback
def extract_score(feedback):

    match = re.search(r"Score:\s*(\d+)", feedback)

    if match:
        return int(match.group(1))

    return 0