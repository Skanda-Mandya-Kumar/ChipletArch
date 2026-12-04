import math
def link_cycles(payload_bytes, bytes_per_cycle, fixed_latency, header_bytes=0):
    if min(payload_bytes,fixed_latency,header_bytes)<0 or bytes_per_cycle<=0:
        raise ValueError("invalid link parameters")
    return fixed_latency+math.ceil((payload_bytes+header_bytes)/bytes_per_cycle)
