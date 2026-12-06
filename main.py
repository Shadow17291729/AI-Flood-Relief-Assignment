
import sys
import math
import random
import time


def d1(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


def d2(a, b, c, d):
    e = c[b["home"]]
    f = [(d[v][0], d[v][1]) for v in a]

    g = 0.0
    h = e

    for j in f:
        g += d1(h, j)
        h = j

    g += d1(h, e)

    return g


def r1(a):
    with open(a) as f:
        b = list(map(float, f.read().split()))

    e = 0

    f = b[e]
    e += 1

    g = b[e]
    e += 1

    h = tuple(b[e:e+6])
    e += 6

    i = int(b[e])
    e += 1

    j = []

    for k in range(i):
        j.append((b[e], b[e+1]))
        e += 2

    i = int(b[e])
    e += 1

    k = []

    for l in range(i):
        m, n, o = b[e:e+3]
        k.append((m, n, int(o)))
        e += 3

    i = int(b[e])
    e += 1

    l = []

    for m in range(i):
        n, o, p, q, r = b[e:e+5]
        e += 5

        l.append({
            "home": int(n) - 1,
            "wcap": o,
            "dcap": p,
            "F": q,
            "alpha": r
        })

    return f, g, h, j, k, l


def a1(a, b, c, d, meal_remaining=None, other_remaining=None):
    e, f, g, h, i, j = d

    k = b["wcap"]

    l = {v: [0, 0, 0] for v in a}

    if meal_remaining is None:
        meal_remaining = {
            v: 9 * c[v][2] for v in a
        }

    if other_remaining is None:
        other_remaining = {
            v: c[v][2] for v in a
        }

    m = dict(meal_remaining)
    n = dict(other_remaining)

    o = [
        (h / g, 1, g, h),
        (f / e, 0, e, f),
        (j / i, 2, i, j)
    ]

    o.sort(reverse=True)

    for q, r, s, t in o:
        for u in a:

            if r == 2:
                v = n[u]
            else:
                v = m[u]

            w = min(v, int((k + 1e-9) / s))

            l[u][r] = w
            k -= w * s

            if r == 2:
                n[u] -= w
            else:
                m[u] -= w

    q = 0
    r = 0

    for s in a:
        t, u, v = l[s]

        q += t * f + u * h + v * j
        r += t * e + u * g + v * i

    meal_used = {}
    other_used = {}

    for s in a:
        meal_used[s] = (
            l[s][0] + l[s][1]
        )

        other_used[s] = l[s][2]

    return l, q, r, meal_used, other_used


def e1(a, b, c, d, e, f,
       meal_remaining=None, other_remaining=None):

    g = c[b]

    if not a:
        return None

    h = d2(a, g, d, e)

    if h > g["dcap"] + 1e-9:
        return None

    i, j, k, meal_used, other_used = a1(
        a, g, e, f,
        meal_remaining,
        other_remaining
    )

    if k > g["wcap"] + 1e-9:
        return None

    l = g["F"] + g["alpha"] * h

    return {
        "route": a,
        "helicopter": b,
        "distance": h,
        "deliveries": i,
        "value": j,
        "weight": k,
        "cost": l,
        "score": j - l,
        "meal_used": meal_used,
        "other_used": other_used
    }


def e2(a, b, c, d, e, f):

    g = 0.0
    h = [0.0] * len(b)

    meal_remaining = {
        v: 9 * c[v][2] for v in range(len(c))
    }

    other_remaining = {
        v: c[v][2] for v in range(len(c))
    }

    for k, l in a:

        if not l:
            return float("-inf")

        n = e1(
            l, k, b, c, d, e,
            meal_remaining,
            other_remaining
        )

        if n is None:
            return float("-inf")

        h[k] += n["distance"]
        g += n["score"]

        for v, amount in n["meal_used"].items():
            meal_remaining[v] -= amount

        for v, amount in n["other_used"].items():
            other_remaining[v] -= amount

    for k in range(len(b)):
        if h[k] > f + 1e-9:
            return float("-inf")

    return g


def c1(a, b, c, d, e):

    f = []
    g = [0.0] * len(a)

    for i in range(len(c)):

        j = -1
        k = 0
        l = None

        for m in range(len(a)):

            n = e1(
                [i], m, a, b, c, d
            )

            if n is None:
                continue

            if g[m] + n["distance"] > e + 1e-9:
                continue

            if n["score"] > k:
                k = n["score"]
                j = m
                l = n

        if j != -1:
            f.append((j, [i]))
            g[j] += l["distance"]

    return f


def g1(a, b, c, d, e, f):

    for g in range(3):

        h = [(k, v.copy()) for k, v in a]

        if not h:
            return h, e2(h, b, c, d, e, f)

        j = random.randint(0, 3)

        if j == 0:

            k = random.randrange(len(h))
            l, m = h[k]

            if not m:
                continue

            n = random.choice(m)
            m.remove(n)

            if not m:
                h.pop(k)

            if h and random.random() < 0.7:

                o = random.randrange(len(h))
                p, q = h[o]
                q.append(n)

            else:

                o = random.randrange(len(b))
                h.append((o, [n]))

        elif j == 1:

            if len(h) < 2:
                continue

            k, l = random.sample(range(len(h)), 2)

            m, n = h[k]
            o, p = h[l]

            if not n or not p:
                continue

            q = random.choice(n)
            r = random.choice(p)

            n.remove(q)
            p.remove(r)

            n.append(r)
            p.append(q)

        elif j == 2:

            if len(h) < 2:
                continue

            k, l = random.sample(range(len(h)), 2)

            m, n = h[k]
            o, p = h[l]

            if m != o:
                continue

            q = n + p
            h.append((m, q))

            for r in sorted([k, l], reverse=True):
                h.pop(r)

        elif j == 3:

            k = random.randrange(len(h))
            l, m = h[k]

            if len(m) < 2:
                continue

            m.reverse()

        h = [(k, l) for k, l in h if l]

        o = e2(h, b, c, d, e, f)

        if o != float("-inf"):
            return h, o

    return a, e2(a, b, c, d, e, f)


def s1(a, b, c, d, e, f, g):

    h = [(k, v.copy()) for k, v in a]

    i = e2(h, b, c, d, e, f)

    if i == float("-inf"):
        return h, i

    j = [(k, v.copy()) for k, v in h]
    k = i

    l = max(1.0, abs(i) * 0.05)

    m = time.monotonic()
    n = m + max(0.05, g * 60 * 0.90)

    while time.monotonic() < n:

        o, p = g1(h, b, c, d, e, f)

        q = p - i

        if q > 0:

            h = o
            i = p

        elif l > 1e-12:

            r = math.exp(max(-700, q / l))

            if random.random() < r:
                h = o
                i = p

        # Always check whether the current solution is the best
        if i > k:

            j = [(x, v.copy()) for x, v in h]
            k = i

        l *= 0.995

        if l < 0.01:
            l = max(0.01, abs(k) * 0.02)

    return j, k


def w1(a, b, c, d, e, f, g):

    h = [[] for _ in range(c)]

    meal_remaining = {
        v: 9 * d[v][2] for v in range(len(d))
    }

    other_remaining = {
        v: d[v][2] for v in range(len(d))
    }

    for i, j in b:

        k = e1(
            j, i, d, e, f, g,
            meal_remaining,
            other_remaining
        )

        if k is not None:

            h[i].append(k)

            for v, amount in k["meal_used"].items():
                meal_remaining[v] -= amount

            for v, amount in k["other_used"].items():
                other_remaining[v] -= amount

    with open(a, "w") as i:

        for j in range(c):

            i.write(f"{j+1} {len(h[j])}\n")

            for k in h[j]:

                l = k["deliveries"]

                m = sum(x[0] for x in l.values())
                n = sum(x[1] for x in l.values())
                o = sum(x[2] for x in l.values())

                p = [
                    m, n, o,
                    len(k["route"])
                ]

                for q in k["route"]:

                    r, s, t = l[q]
                    p.extend([q + 1, r, s, t])

                i.write(" ".join(map(str, p)) + "\n")

            i.write("-1\n")


def m1():

    if len(sys.argv) != 3:

        print("Usage: python3 main.py input.txt output.txt")
        return

    a, b, c, d, e, f = r1(sys.argv[1])

    g = c1(
        f, d, e, c, b
    )

    h, i = s1(
        g, f, d, e, c, b, a
    )

    w1(
        sys.argv[2], h, len(f),
        f, d, e, c
    )

    print("Best score:", i)
    print("Number of trips:", len(h))
    print("Output saved successfully.")


if __name__ == "__main__":
    m1()
