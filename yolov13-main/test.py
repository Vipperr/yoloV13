import yaml
import cv2
import os
from collections import defaultdict

# 统计标注框宽高比
def analyze_annotations(yaml_path):
    with open(yaml_path) as f:
        data = yaml.safe_load(f)
    
    ratios = defaultdict(list)
    for split in ['train', 'val']:
        img_dir = data[split]
        label_dir = img_dir.replace('images', 'labels')
        
        for img_file in os.listdir(img_dir):
            if not img_file.endswith('.jpg'):
                continue
                
            label_file = os.path.join(label_dir, img_file.replace('.jpg', '.txt'))
            if not os.path.exists(label_file):
                continue
                
            with open(label_file) as lf:
                for line in lf:
                    cls, x, y, w, h = map(float, line.strip().split())
                    ratios[data['names'][int(cls)]].append(h/w)  # 高度/宽度比

    for cls, r_list in ratios.items():
        print(f"{cls}: 平均高宽比 {sum(r_list)/len(r_list):.2f} (最大{max(r_list):.2f}, 最小{min(r_list):.2f})")

analyze_annotations("/home/bpz/yolo系列网课/yolov13-main/dataset.yaml")
