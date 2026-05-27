import time
import argparse
from pathlib import Path
from urllib.parse import urlparse

from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import sync_playwright


UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/120.0.0.0 Safari/537.36"
)

UPLOAD_DIR = Path("I:/product8/p074CampusFleaMarket/backend/upload")

TARGETS = {
    "avatar_admin.jpg": "校园二手平台 管理员 男老师 真实人像",
    "avatar_admin2.jpg": "校园电商 运营人员 男性 真实头像",
    "avatar_001.jpg": "中国大学生 男生 校园 真实头像",
    "avatar_002.jpg": "中国大学生 女生 校园 真实头像",
    "avatar_003.jpg": "理工科 男大学生 校园 人像",
    "avatar_004.jpg": "文科 女大学生 校园 人像",
    "avatar_005.jpg": "年轻 男大学生 校园生活 真实照片",
    "avatar_006.jpg": "年轻 女大学生 校园生活 真实照片",
    "avatar_007.jpg": "阳光 男大学生 校园 户外 人像",
    "avatar_008.jpg": "清新 女大学生 图书馆 人像",
    "avatar_009.jpg": "中国 男大学生 微笑 人像 真实",
    "avatar_010.jpg": "中国 女大学生 微笑 人像 真实",
    "goods_math.jpg": "高等数学 教材 书本 二手 实拍",
    "goods_math2.jpg": "大学 数学教材 习题册 实拍",
    "goods_laptop.jpg": "小米 笔记本电脑 Air 13 二手 实拍",
    "goods_laptop2.jpg": "笔记本电脑 键盘 开合 细节 实拍",
    "goods_fridge.jpg": "宿舍 小冰箱 迷你冰箱 实拍",
    "goods_shoes.jpg": "耐克 跑步鞋 运动鞋 实拍",
    "goods_shoes2.jpg": "跑步鞋 鞋底 细节 实拍",
    "goods_cet4.jpg": "大学英语四级 真题 试卷 资料书 实拍",
    "goods_badminton.jpg": "羽毛球拍 单拍 实拍",
    "goods_guitar.jpg": "民谣吉他 入门 吉他 实拍",
    "goods_guitar2.jpg": "吉他 琴弦 琴包 配件 实拍",
    "goods_ipad.jpg": "平板电脑 iPad 实拍 桌面",
    "goods_ipad2.jpg": "平板电脑 保护壳 支架 实拍",
    "goods_jacket.jpg": "男款 轻薄羽绒服 挂拍 实拍",
    "goods_face.jpg": "洁面套装 护肤品 未拆封 实拍",
    "goods_zz.jpg": "考研政治 要点手册 复习书 实拍",
    "goods_cabinet.jpg": "宿舍 收纳 抽屉柜 四层 实拍",
}

# Legacy user avatar filenames existing in this project.
LEGACY_USER_AVATARS = {
    "avatar01.jpg": "中国大学生 男生 校园 真实头像",
    "avatar02.jpg": "中国大学生 女生 校园 真实头像",
    "avatar03.jpg": "理工科 男大学生 校园 人像",
    "avatar04.jpg": "文科 女大学生 校园 人像",
    "avatar05.jpg": "年轻 男大学生 校园生活 真实照片",
    "avatar06.jpg": "年轻 女大学生 校园生活 真实照片",
    "avatar07.jpg": "阳光 男大学生 校园 户外 人像",
    "avatar08.jpg": "清新 女大学生 图书馆 人像",
    "avatar09.jpg": "中国 男大学生 微笑 人像 真实",
    "avatar10.jpg": "中国 女大学生 微笑 人像 真实",
}

TARGETS.update(LEGACY_USER_AVATARS)


def screenshot_first_result(page, path: Path) -> tuple[bool, str]:
    candidate = page.locator(
        "img[src^='http'], img[data-src^='http']"
    ).filter(has_not_text="").first
    try:
        candidate.wait_for(state="visible", timeout=8000)
        box = candidate.bounding_box()
        if not box or box["width"] < 80 or box["height"] < 80:
            # Try to find a larger visible image block.
            img_count = page.locator("img[src^='http'], img[data-src^='http']").count()
            for idx in range(min(img_count, 20)):
                loc = page.locator("img[src^='http'], img[data-src^='http']").nth(idx)
                b = loc.bounding_box()
                if b and b["width"] >= 120 and b["height"] >= 120:
                    candidate = loc
                    break
        path.parent.mkdir(parents=True, exist_ok=True)
        candidate.screenshot(path=str(path), type="jpeg", quality=88)
        if path.stat().st_size <= 1024:
            return False, "TOO_SMALL"
        src = candidate.get_attribute("src") or candidate.get_attribute("data-src") or "NO_SRC"
        return True, src
    except Exception:
        return False, "SCREENSHOT_FAILED"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only-user-avatars", action="store_true")
    args = parser.parse_args()

    targets = TARGETS
    if args.only_user_avatars:
        targets = {k: v for k, v in TARGETS.items() if k.startswith("avatar")}

    success = []
    failed = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page(user_agent=UA)
        page.goto("https://pic.sogou.com/", wait_until="domcontentloaded", timeout=60000)

        for file_name, query in targets.items():
            target = UPLOAD_DIR / file_name
            search_url = f"https://pic.sogou.com/pics?query={query}&mode=1&start=0&xml_len=48"
            try:
                page.goto(search_url, wait_until="domcontentloaded", timeout=60000)
                page.wait_for_timeout(2200)
                ok, image_url = screenshot_first_result(page, target)
                if ok:
                    success.append((file_name, query, image_url))
                    print(f"[OK] {file_name} <- {image_url}")
                else:
                    failed.append((file_name, query, image_url or "NO_URL"))
                    print(f"[FAIL] {file_name} query={query}")
            except PlaywrightTimeoutError:
                failed.append((file_name, query, "TIMEOUT"))
                print(f"[TIMEOUT] {file_name} query={query}")
            time.sleep(2.0)

        browser.close()

    print(f"SUCCESS={len(success)} FAIL={len(failed)}")
    if failed:
        print("FAILED_ITEMS:")
        for item in failed:
            print(item)


if __name__ == "__main__":
    main()
