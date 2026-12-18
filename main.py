import os
from _heapq import heappush, heappop, heapify


def main():
    in_dir = os.environ.get("MF_IN", "/input")
    out_dir = os.environ.get("MF_OUT", "/output")
    name = ""
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if not name:
        return
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    pos = 1
    lines = []
    append_line = lines.append
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        end = pos + 3 * m
        us = nums[pos:end:3]
        vs = nums[pos + 1:end:3]
        ws = nums[pos + 2:end:3]
        pos = end
        adj = [[] for _ in range(n)]
        for u, v, w in zip(us, vs, ws):
            adj[u].append((v << 20) | w)
        dist = [1 << 62] * n
        count = 0
        total = 0
        use_dial = False
        if m >= 6000:
            step = m // 256
            sample = ws[::step][:256]
            sample.sort()
            if sample[len(sample) // 2] <= 1024:
                use_dial = True
        if use_dial:
            start = []
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    start.append(h)
            buckets = {0: start}
            keys = [0]
            done = False
            while keys and not done:
                d = heappop(keys)
                bucket = buckets.pop(d, None)
                if bucket is None:
                    continue
                i = 0
                while i < len(bucket):
                    u = bucket[i]
                    i += 1
                    if dist[u] != d:
                        continue
                    count += 1
                    total += d
                    if count == n:
                        done = True
                        break
                    for e in adj[u]:
                        v = e >> 20
                        nd = d + (e & 1048575)
                        if nd < dist[v]:
                            dist[v] = nd
                            if nd == d:
                                bucket.append(v)
                            else:
                                b = buckets.get(nd)
                                if b is None:
                                    buckets[nd] = [v]
                                    heappush(keys, nd)
                                else:
                                    b.append(v)
        else:
            heap = []
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    heap.append(h)
            heapify(heap)
            push = heappush
            pop = heappop
            while heap:
                code = pop(heap)
                d = code >> 13
                u = code & 8191
                if d != dist[u]:
                    continue
                count += 1
                total += d
                if count == n:
                    break
                for e in adj[u]:
                    v = e >> 20
                    nd = d + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd << 13) | v)
        append_line(str(count) + " " + str(total))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(lines) + "\n")


main()
