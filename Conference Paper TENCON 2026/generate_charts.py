from PIL import Image, ImageDraw, ImageFont
import os

# Create accuracy comparison chart using PIL
def create_accuracy_chart():
    # Chart dimensions: 3.5" x 2.2" at 100 DPI = 350 x 220 pixels
    width, height = 350, 220
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    # Try to use a decent font, fallback to default
    try:
        font_title = ImageFont.truetype("arial.ttf", 11)
        font_label = ImageFont.truetype("arial.ttf", 8)
        font_value = ImageFont.truetype("arial.ttf", 7)
    except:
        font_title = ImageFont.load_default()
        font_label = ImageFont.load_default()
        font_value = ImageFont.load_default()
    
    # Title
    draw.text((10, 5), "Mean Scores per Participant", fill='black', font=font_title)
    
    # Data
    participants = ['P1', 'P2', 'P3', 'P4', 'P5']
    simcse = [78, 76, 77, 76, 77]
    teacher = [71, 74, 72, 59, 67]
    
    # Chart area
    chart_top = 25
    chart_left = 40
    chart_right = 320
    chart_bottom = 190
    chart_height = chart_bottom - chart_top
    
    # Draw axes
    draw.line([(chart_left, chart_top), (chart_left, chart_bottom)], fill='black', width=2)
    draw.line([(chart_left, chart_bottom), (chart_right, chart_bottom)], fill='black', width=2)
    
    # Y-axis labels (0-85)
    for i in range(0, 90, 20):
        y = chart_bottom - (i / 85.0 * chart_height)
        draw.line([(chart_left-3, y), (chart_left, y)], fill='black', width=1)
        draw.text((10, y-3), str(i), fill='black', font=font_value)
    
    # Bar positions
    bar_width = 15
    spacing = 55
    
    for idx, (p, s, t) in enumerate(zip(participants, simcse, teacher)):
        x_pos = chart_left + 20 + idx * spacing
        
        # SimCSE bar (orange)
        s_height = (s / 85.0) * chart_height
        s_top = chart_bottom - s_height
        draw.rectangle([x_pos, s_top, x_pos + bar_width - 2, chart_bottom], 
                       fill='#FFA500', outline='black', width=1)
        draw.text((x_pos, chart_bottom + 3), str(s), fill='black', font=font_value)
        
        # Teacher bar (green)
        t_height = (t / 85.0) * chart_height
        t_top = chart_bottom - t_height
        draw.rectangle([x_pos + bar_width, t_top, x_pos + bar_width * 2, chart_bottom], 
                       fill='#90EE90', outline='black', width=1)
        draw.text((x_pos + bar_width, chart_bottom + 3), str(t), fill='black', font=font_value)
        
        # Participant label
        draw.text((x_pos + 5, chart_bottom + 15), p, fill='black', font=font_value)
    
    # Legend
    draw.rectangle([(chart_right - 80, chart_top), (chart_right - 5, chart_top + 30)], 
                   fill='#F0F0F0', outline='black', width=1)
    draw.rectangle([(chart_right - 75, chart_top + 3), (chart_right - 65, chart_top + 10)], 
                   fill='#FFA500', outline='black', width=1)
    draw.text((chart_right - 60, chart_top + 2), 'SimCSE', fill='black', font=font_label)
    
    draw.rectangle([(chart_right - 75, chart_top + 14), (chart_right - 65, chart_top + 21)], 
                   fill='#90EE90', outline='black', width=1)
    draw.text((chart_right - 60, chart_top + 13), 'Teacher', fill='black', font=font_label)
    
    img.save('images/accuracy_comparison.png')
    print("✓ accuracy_comparison.png created")

def create_deviation_chart():
    # Chart dimensions: 350 x 220 pixels
    width, height = 350, 220
    img = Image.new('RGB', (width, height), color='white')
    draw = ImageDraw.Draw(img)
    
    try:
        font_title = ImageFont.truetype("arial.ttf", 11)
        font_label = ImageFont.truetype("arial.ttf", 8)
        font_value = ImageFont.truetype("arial.ttf", 7)
    except:
        font_title = ImageFont.load_default()
        font_label = ImageFont.load_default()
        font_value = ImageFont.load_default()
    
    # Title
    draw.text((5, 5), "SimCSE Deviation from Teacher", fill='black', font=font_title)
    
    # Data
    participants = ['P1', 'P2', 'P3', 'P4', 'P5']
    deviations = [9.71, 5.03, 8.59, 16.66, 7.72]
    
    # Chart area
    chart_top = 25
    chart_left = 40
    chart_right = 320
    chart_bottom = 190
    chart_height = chart_bottom - chart_top
    max_deviation = 20
    
    # Draw axes
    draw.line([(chart_left, chart_top), (chart_left, chart_bottom)], fill='black', width=2)
    draw.line([(chart_left, chart_bottom), (chart_right, chart_bottom)], fill='black', width=2)
    
    # Y-axis labels (0-20)
    for i in range(0, 25, 5):
        y = chart_bottom - (i / max_deviation * chart_height)
        draw.line([(chart_left-3, y), (chart_left, y)], fill='black', width=1)
        draw.text((10, y-3), str(i), fill='black', font=font_value)
    
    # Bars
    bar_width = 30
    spacing = 55
    
    for idx, (p, dev) in enumerate(zip(participants, deviations)):
        x_pos = chart_left + 20 + idx * spacing
        
        # Bar (orange)
        dev_height = (dev / max_deviation) * chart_height
        dev_top = chart_bottom - dev_height
        draw.rectangle([x_pos, dev_top, x_pos + bar_width, chart_bottom], 
                       fill='#FFA500', outline='black', width=1)
        draw.text((x_pos + 3, dev_top - 10), f'{dev:.1f}', fill='black', font=font_value)
        
        # Participant label
        draw.text((x_pos + 8, chart_bottom + 3), p, fill='black', font=font_value)
    
    # Y-axis label
    draw.text((10, 100), 'MAD', fill='black', font=font_value)
    
    img.save('images/accuracy_deviation.png')
    print("✓ accuracy_deviation.png created")

if __name__ == "__main__":
    create_accuracy_chart()
    create_deviation_chart()
    print("\nBoth charts generated successfully!")
    print("Saved to: images/accuracy_comparison.png and images/accuracy_deviation.png")
