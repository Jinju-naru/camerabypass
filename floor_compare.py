import argparse

import cv2
import numpy as np


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("empty", help="ไฟล์ภาพตอนพื้นว่าง")
    parser.add_argument("current", help="ไฟล์ภาพปัจจุบัน")
    parser.add_argument("--floor", nargs=8, type=int, required=True,
                        metavar="N", help="x y ของมุมพื้น 4 มุม")
    parser.add_argument("--diff", type=int, default=30,
                        help="ความต่างสีขั้นต่ำต่อพิกเซล ไม่ใช่เปอร์เซ็นต์")
    args = parser.parse_args()

    empty = cv2.imread(args.empty)
    current = cv2.imread(args.current)

    if empty is None or current is None:
        parser.error("เปิดรูปไม่ได้ ตรวจชื่อไฟล์และตำแหน่งไฟล์อีกครั้ง")
    if empty.shape != current.shape:
        parser.error("ภาพคู่นี้ต้องมีขนาดเท่ากันและถ่ายจากกล้องมุมเดิม")
    if not 1 <= args.diff <= 255:
        parser.error("--diff ต้องอยู่ระหว่าง 1 ถึง 255")

    corners = np.array(args.floor, dtype=np.int32).reshape(4, 2)
    height, width = empty.shape[:2]

    if any(not (0 <= x < width and 0 <= y < height) for x, y in corners):
        parser.error("พิกัดมุมพื้นต้องอยู่ในภาพ")
    if not cv2.isContourConvex(corners):
        parser.error("เลือกมุมพื้นตามลำดับ ซ้ายบน ขวาบน ขวาล่าง ซ้ายล่าง")

    # แปลงโซนพื้นจากมุมกล้องให้เป็นภาพมองตรงขึ้น
    size = 400
    target = np.float32([
        [0, 0], [size - 1, 0],
        [size - 1, size - 1], [0, size - 1],
    ])
    transform = cv2.getPerspectiveTransform(corners.astype(np.float32), target)

    def prepare(image):
        floor = cv2.warpPerspective(image, transform, (size, size))
        return cv2.GaussianBlur(floor, (5, 5), 0)

    difference = cv2.absdiff(prepare(empty), prepare(current))
    changed = np.max(difference, axis=2) >= args.diff

    used_pct = 100.0 * np.count_nonzero(changed) / changed.size
    free_pct = 100.0 - used_pct

    print(f"พื้นที่ว่างโดยประมาณ: {free_pct:.1f}%")
    print(f"พื้นที่ใช้ไปหรือถูกบังโดยประมาณ: {used_pct:.1f}%")
    print("ผลนี้ใช้เปรียบเทียบภาพเท่านั้น ยังไม่ตัดสินว่าเข้าได้หรือไม่")


if __name__ == "__main__":
    main()