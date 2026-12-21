import html, json
def text_report(s):
    lines=["Hotel Booking Analytics Report","="*36,f"Bookings: {s['bookings']} (active {s['active']})",
           f"Revenue: {s['revenue']:.2f}",f"ADR: {s['adr']:.2f}",f"RevPAR: {s['revpar']:.2f}",
           f"Occupancy: {s['occupancy']:.1%}",f"Cancellation rate: {s['cancellation_rate']:.1%}",
           f"No-show rate: {s['no_show_rate']:.1%}","","Channel mix:"]
    for k,v in s["channel_mix"].items(): lines.append(f"  {k}: {v['count']} ({v['share']:.1%}) revenue {v['revenue']:.2f}")
    lines.append("Room type mix:")
    for k,v in s["room_type_mix"].items(): lines.append(f"  {k}: {v['count']} ({v['share']:.1%}) revenue {v['revenue']:.2f}")
    return "\n".join(lines)
def markdown_report(s):
    return "# Hotel Booking Analytics\n\n| Metric | Value |\n|---|---|\n" + "\n".join(
        f"| {k} | {s[k]} |" for k in ("bookings","active","revenue","adr","revpar","occupancy","cancellation_rate"))
def html_report(s):
    rows="".join(f"<tr><td>{html.escape(str(k))}</td><td>{html.escape(str(s[k]))}</td></tr>" for k in ("bookings","active","revenue","adr","revpar","occupancy"))
    return f"<!doctype html><html><head><meta charset='utf-8'><title>Hotel Analytics</title></head><body><h1>Hotel Booking Analytics</h1><table>{rows}</table></body></html>"
def json_report(s): return json.dumps(s,indent=2,default=str)
def render(s,fmt="text"):
    return {"text":text_report,"markdown":markdown_report,"md":markdown_report,"html":html_report,"json":json_report}[fmt](s)
