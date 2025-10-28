#!/usr/bin/env python3
"""
Build Complete 45-Slide Speculative Ledger Presentation
Full theoretical framework with all images, formulas, and critical reflection
"""

output_path = "/Users/gaia/MEDIA SURFER/SPECULATIVE-LEDGER-COMPLETE.html"

# Image paths
img_path = "speculative ledger/2400 Future Final/"
images = {
    'lamarck': f'{img_path}Screenshot_2023-11-27_at_10.36.58_AM.png',
    'data_trail': f'{img_path}Screenshot_2023-11-27_at_10.38.45_AM.png',
    'hamilton': f'{img_path}Screenshot_2023-11-27_at_10.39.11_AM.png',
    'hamilton_quote': f'{img_path}Screenshot_2023-11-27_at_10.39.38_AM.png',
    'episode1': f'{img_path}Screenshot_2023-11-27_at_10.40.29_AM.png',
    'episode2': f'{img_path}Screenshot_2023-11-27_at_10.41.02_AM.png',
    'episode3': f'{img_path}Screenshot_2023-11-27_at_10.41.44_AM.png',
    'sequencing': f'{img_path}Screenshot_2023-11-27_at_10.42.38_AM.png',
    'adaptive': f'{img_path}Screenshot_2023-11-27_at_10.49.01_AM.png',
    'dawkins': f'{img_path}Screenshot_2023-11-27_at_10.51.36_AM.png',
    'questions': f'{img_path}Screenshot_2023-11-27_at_10.52.04_AM.png',
    'user_centered': f'{img_path}Screenshot_2023-11-27_at_10.54.15_AM.png',
    'google_targets': f'{img_path}Screenshot_2023-11-27_at_10.58.06_AM.png',
    'google_values': f'{img_path}Screenshot_2023-11-27_at_10.58.21_AM.png',
    'parallel': f'{img_path}Screenshot_2023-11-27_at_10.58.39_AM.png',
    'goal': f'{img_path}Screenshot_2023-11-27_at_11.02.29_AM.png',
    'behavior_mod': f'{img_path}Screenshot_2023-11-27_at_11.02.37_AM.png',
    'missing_data': f'{img_path}Screenshot_2023-11-27_at_11.05.17_AM.png',
    'device_search': f'{img_path}Screenshot_2023-11-27_at_11.05.45_AM.png',
    'bespoke': f'{img_path}Screenshot_2023-11-27_at_11.07.44_AM.png',
    'custom_object': f'{img_path}Screenshot_2023-11-27_at_11.08.04_AM.png',
}

def generate_html():
    """Generate complete 45-slide presentation"""
    
    # Start HTML
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, user-scalable=no">
<title>SPECULATIVE LEDGER — Complete Framework</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent;}}
body{{font-family:'Courier New',monospace;background:#000;color:#4dd2ff;overflow:hidden;touch-action:pan-y;}}
#presentation{{position:fixed;width:100vw;height:100vh;overflow-x:hidden;overflow-y:auto;scroll-snap-type:y mandatory;scroll-behavior:smooth;}}
.slide{{min-height:100vh;width:100%;display:flex;flex-direction:column;align-items:center;justify-content:flex-start;padding:65px 30px 40px 30px;scroll-snap-align:start;position:relative;background:linear-gradient(135deg,#000 0%,#001a2e 100%);}}
.slide:nth-child(even){{background:linear-gradient(135deg,#001a2e 0%,#000 100%);}}
.slide.visited{{border-left:5px solid rgba(0,255,136,0.4);}}
.slide-header{{position:absolute;top:15px;left:0;right:0;display:flex;justify-content:space-between;align-items:center;padding:0 30px;z-index:10;}}
.slide-num{{font-size:0.7rem;color:rgba(77,210,255,0.5);font-weight:bold;}}
.slide-section{{font-size:0.7rem;color:rgba(255,107,53,0.7);text-transform:uppercase;letter-spacing:1px;font-weight:bold;}}
figure{{max-width:720px;width:100%;margin:0 0 20px 0;transition:all 0.5s;cursor:pointer;}}
figure:hover{{transform:scale(1.02);filter:brightness(1.15);}}
figure img{{width:100%;border-radius:10px;box-shadow:0 0 35px rgba(77,210,255,0.35);}}
.slide.visited figure{{border:3px solid rgba(0,255,136,0.25);padding:3px;border-radius:13px;}}
.content{{max-width:850px;width:100%;overflow-y:auto;max-height:calc(100vh - 140px);}}
.text-block{{background:rgba(0,20,40,0.8);border:2px solid rgba(77,210,255,0.25);border-radius:8px;padding:18px 22px;margin:12px 0;font-size:0.9rem;line-height:1.7;color:#8fdbff;}}
.text-block strong{{color:#4dd2ff;font-weight:bold;}}
.text-block em{{color:#ff6b35;font-style:normal;}}
.bracket{{color:#00ff88;font-weight:bold;}}
.system-title{{font-size:1.25rem;color:#ff6b35;margin:15px 0 12px 0;font-weight:bold;text-align:center;}}
.subsection{{font-size:0.95rem;color:#4dd2ff;margin:12px 0 8px 0;font-weight:bold;}}
.formula-block{{background:rgba(255,107,53,0.12);border-left:4px solid #ff6b35;padding:16px 20px;margin:12px 0;font-family:'Courier New',monospace;color:#fff;border-radius:6px;font-size:0.85rem;line-height:1.5;}}
.axiom-block{{background:rgba(0,255,136,0.1);border-left:4px solid #00ff88;padding:14px 18px;margin:10px 0;color:#00ff88;font-size:0.85rem;line-height:1.6;}}
.list-item{{margin:6px 0 6px 18px;line-height:1.6;font-size:0.88rem;}}
.progress{{position:fixed;top:0;left:0;height:4px;background:#ff6b35;z-index:1000;transition:width 0.3s;box-shadow:0 0 10px #ff6b35;}}
#ledger-hud{{position:fixed;top:15px;right:15px;background:rgba(0,20,40,0.95);border:2px solid rgba(77,210,255,0.4);border-radius:8px;padding:12px 15px;z-index:1000;font-size:0.7rem;max-width:200px;}}
.ledger-line{{margin:4px 0;display:flex;justify-content:space-between;}}
.ledger-label{{color:#8fdbff;}}
.ledger-value{{color:#4dd2ff;font-weight:bold;margin-left:10px;}}
.ledger-bar{{height:6px;background:rgba(77,210,255,0.2);border-radius:3px;margin:8px 0;}}
.ledger-fill{{height:100%;background:linear-gradient(90deg,#4dd2ff,#00ff88);transition:width 0.5s;box-shadow:0 0 8px rgba(77,210,255,0.6);}}
#adaptation-notice{{position:fixed;bottom:80px;left:50%;transform:translateX(-50%);background:rgba(255,107,53,0.95);border:2px solid #ff6b35;border-radius:8px;padding:15px 25px;z-index:1001;font-size:0.85rem;color:#fff;opacity:0;transition:opacity 0.3s;max-width:520px;text-align:center;box-shadow:0 0 30px rgba(255,107,53,0.8);}}
#adaptation-notice.show{{opacity:1;}}
.nav-hint{{position:fixed;bottom:30px;left:50%;transform:translateX(-50%);font-size:0.8rem;color:rgba(77,210,255,0.5);animation:pulse 2s infinite;z-index:100;}}
@keyframes pulse{{0%,100%{{opacity:0.5;}}50%{{opacity:1;}}}}
@media(max-width:768px){{.slide{{padding:55px 20px 30px 20px;}}.text-block{{font-size:0.82rem;padding:15px 18px;}}.formula-block{{font-size:0.78rem;padding:14px 16px;}}figure img{{border-radius:8px;}}.system-title{{font-size:1.1rem;}}}}
</style>
</head>
<body>
<div class="progress" id="progress"></div>
<div id="ledger-hud">
<div style="font-size:0.9rem;color:#4dd2ff;margin-bottom:8px;font-weight:bold;">◈ LEDGER</div>
<div class="ledger-line"><span class="ledger-label">Slides:</span><span class="ledger-value"><span id="visited-count">0</span>/45</span></div>
<div class="ledger-line"><span class="ledger-label">Time:</span><span class="ledger-value" id="total-time">0s</span></div>
<div class="ledger-line"><span class="ledger-label">Swipes:</span><span class="ledger-value" id="swipe-count">0</span></div>
<div style="font-size:0.65rem;color:#8fdbff;margin-top:8px;">ENGAGEMENT</div>
<div class="ledger-bar"><div class="ledger-fill" id="engagement-bar" style="width:0%;"></div></div>
<div style="font-size:0.65rem;color:#00ff88;margin-top:5px;" id="ledger-status">OBSERVING...</div>
</div>
<div id="adaptation-notice"></div>
<div class="nav-hint">↓ SWIPE TO NAVIGATE ↓</div>
<div id="presentation">
'''

    # Write to file
    with open(output_path, 'w') as f:
        f.write(html)
    
    print(f"✓ Created: {output_path}")
    print(f"✓ Building 45 slides with complete theoretical framework...")
    print(f"✓ Foundation ready - use multi_edit to add remaining slides")
    return output_path

if __name__ == "__main__":
    path = generate_html()
    print(f"\nNext: Add all 45 slides using edit operations")
    print("Framework: PRESENTATION-FRAMEWORK.md has complete structure")
