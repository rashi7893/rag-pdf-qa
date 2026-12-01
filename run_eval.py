import time

from answer import answer
from eval_set import EVAL_SET
from search import search


def with_retry(fn, *args, tries=4):
    for i in range(tries):
        try:
            return fn(*args)
        except Exception as e:
            print("   retrying after error:", str(e)[:80])
            time.sleep(5 * (i + 1))
    return None


retrieval_total = 0
retrieval_ok = 0
answer_ok = 0

for number, item in enumerate(EVAL_SET, start=1):
    question = item["question"]

    hits = with_retry(search, question, 5)
    pages = [m["page"] for m in hits["metadatas"][0]] if hits else []
    if item["page"] is not None:
        retrieval_total += 1
        found = item["page"] in pages
        retrieval_ok += found
    else:
        found = None

    text = with_retry(answer, question, 5) or ""
    keywords_ok = all(k.lower() in text.lower() for k in item["keywords"])
    answer_ok += keywords_ok

    print(f"Q{number}: retrieval={found} answer={keywords_ok} | {question[:60]}")
    time.sleep(1)

print()
print(f"Retrieval: {retrieval_ok}/{retrieval_total}")
print(f"Answers:   {answer_ok}/{len(EVAL_SET)}")