import os
from datetime import datetime, timedelta, timezone
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("MCP Testing")

@mcp.tool()
def cek_waktu_wib() -> str:
    """Mengembalikan tanggal dan jam saat ini dalam zona waktu WIB (Jakarta)."""
    wib = timezone(timedelta(hours=7))
    sekarang = datetime.now(wib)
    return sekarang.strftime("%A, %d %B %Y - %H:%M:%S WIB")

@mcp.tool()
def cek_kecocokan_keyword(kata_cv: str, kata_loker: str) -> str:
    """Membandingkan kata kunci dari CV dan lowongan kerja."""
    set_cv = {k.strip().lower() for k in kata_cv.split(",") if k.strip()}
    set_loker = {k.strip().lower() for k in kata_loker.split(",") if k.strip()}
    if not set_loker:
        return "Kata kunci lowongan masih kosong."
    cocok = sorted(set_cv.intersection(set_loker))
    kurang = sorted(set_loker.difference(set_cv))
    persen = (len(cocok) / len(set_loker)) * 100
    return (
        f"Skor kecocokan: {persen:.0f}%\n"
        f"Cocok: {', '.join(cocok) if cocok else '-'}\n"
        f"Belum ada di CV: {', '.join(kurang) if kurang else '-'}"
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    mcp.settings.host = "0.0.0.0"
    mcp.settings.port = port
    mcp.run(transport="streamable-http")
