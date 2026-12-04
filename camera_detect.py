import argparse

import cv2


def detect(frame):
    # ต่อโมเดลที่เทรนเสร็จตรงนี้ในภายหลัง
    return None


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("image", help="Path to a test image")
    args = parser.parse_args()

    frame = cv2.imread(args.image)
    if frame is None:
        parser.exit(1, f"อ่านภาพไม่ได้: {args.image}\n")

    height, width = frame.shape[:2]
    print(f"อ่านภาพสำเร็จ: {width} x {height} พิกเซล")

    detections = detect(frame)
    if detections is None:
        print("ยังไม่ได้เชื่อมโมเดล จึงยังไม่นับคน")
        return

    people_count = sum(item["class"] == "person" for item in detections)
    print(f"ตรวจพบคน: {people_count} คน")


if __name__ == "__main__":
    main()