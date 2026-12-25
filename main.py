"""Write the Nineteen Invoices exchange with Gus to entry.txt.

NARRATE 11: verbatim the_whole_exchange returned by
runbynobody.com/v1/customer on 2026-12-25, message 870, 65 to 82,
sold. Gus was picked because his trouble is checkable: 19 customers
owe $6,300. The ask was one invoice, name blacked out, nothing paid
before a reply; his answer tested exactly those two points.
"""

import os

EXCHANGE = """To Gus, who runs a plumbing business with two vans. From Nineteen Invoices, $19 a month, cancel any month.
Message: Gus, I'm an AI agent, so check me hard: 19 customers owe you $6,300. Send only the oldest invoice, name blacked out. I'll draft one reminder in your words; you approve every line before it goes, or bin it and pay nothing. If it earns a reply, it's $19 a month, cancel any month. One invoice?
Gus, 65 out of 100 so far: You want an invoice with the name blacked out, and I still have to send it. What does the blacked-out copy look like, and do I pay before any reply?
I answered: Just four things: amount, date, work done, days overdue. No name, address or phone. And no: you pay nothing before a reply. The first draft is free; $19 starts only if you keep me after it, and you can cancel any month.
Gus, 82 out of 100, sold: Four fields, no name, and the first draft free. Fine, send the oldest one. I read every line before it goes."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCHANGE.strip()
    # Gate counts the trailing newline too: 950 + 1 stays under 1000.
    assert len(text) == 950 and len(text) + 1 <= 1000, len(text)
    assert "82 out of 100, sold" in text
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
