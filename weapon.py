
import streamlit as st
import requests
import urllib.parse

# ==========================================
# 1. CẤU HÌNH WEBSITE
# ==========================================

st.set_page_config(
    page_title="World Weapons History",
    page_icon="⚔️",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700&family=Roboto:wght@300;400;500;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Roboto', sans-serif;
}

.stApp {
    background-color: #10151c;
    color: #e8e6df;
}

h1, h2, h3 {
    font-family: 'Cinzel', serif !important;
    color: #d6b36a !important;
}

.hero {
    background: linear-gradient(90deg, #111820, #29313a);
    padding: 45px 30px;
    border-radius: 12px;
    border: 1px solid #76603c;
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 42px;
}

.hero p {
    color: #d1c8b5;
    font-size: 17px;
}

.weapon-card {
    background: #1d2630;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #424b53;
    margin-bottom: 12px;
}

.small-text {
    color: #b5b5b5;
    font-size: 13px;
}

a {
    color: #d6b36a !important;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 2. DỮ LIỆU VŨ KHÍ
# ==========================================

WEAPONS = [
    {
        "name": "Kiếm đồng",
        "english": "Bronze Sword",
        "period": "Thời cổ đại",
        "year": "Khoảng 1600–1200 TCN",
        "country": "Ai Cập, Lưỡng Hà, Hy Lạp",
        "category": "Vũ khí cận chiến",
        "description": """
Kiếm đồng là một trong những loại vũ khí kim loại
quan trọng trong lịch sử nhân loại. Sự xuất hiện
của nó gắn liền với sự phát triển của kỹ thuật
luyện kim thời đại đồ đồng.
""",
        "history": """
Kiếm đồng được sử dụng rộng rãi trong các nền văn
minh cổ đại. Ban đầu, kiếm thường có lưỡi tương đối
ngắn. Sau đó, kỹ thuật đúc đồng phát triển giúp
chế tạo nhiều hình dạng kiếm khác nhau.
""",
        "importance": "Đánh dấu bước phát triển quan trọng của công nghệ luyện kim và chiến tranh cổ đại.",
        "image": "bronze sword ancient Egyptian museum",
        "google": "Bronze Sword Ancient History Museum"
    },
    {
        "name": "Kiếm La Mã Gladius",
        "english": "Roman Gladius",
        "period": "Thời cổ đại",
        "year": "Khoảng thế kỷ III TCN – thế kỷ III",
        "country": "Đế chế La Mã",
        "category": "Vũ khí cận chiến",
        "description": """
Gladius là loại kiếm ngắn nổi tiếng của quân đội
La Mã. Nó gắn liền với hình ảnh các quân đoàn
La Mã trong thời kỳ mở rộng lãnh thổ.
""",
        "history": """
Gladius được sử dụng trong nhiều thế kỷ.
Nó phù hợp với cách chiến đấu có tổ chức
của bộ binh La Mã.
""",
        "importance": "Trở thành biểu tượng của quân đoàn La Mã và chiến tranh thời cổ đại.",
        "image": "Roman gladius sword museum",
        "google": "Roman Gladius sword"
    },
    {
        "name": "Nỏ Trung Hoa",
        "english": "Chinese Crossbow",
        "period": "Thời cổ đại",
        "year": "Khoảng thế kỷ V TCN trở đi",
        "country": "Trung Quốc",
        "category": "Vũ khí tầm xa",
        "description": """
Nỏ Trung Hoa là một trong những hệ thống vũ khí
bắn tên có cơ cấu cơ học phát triển sớm.
""",
        "history": """
Nỏ được sử dụng trong quân đội các triều đại
Trung Hoa. Một số loại nỏ còn được sản xuất
với cơ cấu lặp, cho phép bắn nhiều phát liên tiếp.
""",
        "importance": "Thể hiện sự phát triển của kỹ thuật cơ khí trong lịch sử quân sự.",
        "image": "ancient Chinese crossbow museum",
        "google": "Ancient Chinese Crossbow"
    },
    {
        "name": "Kiếm Viking",
        "english": "Viking Sword",
        "period": "Thời trung đại",
        "year": "Khoảng thế kỷ VIII–XI",
        "country": "Scandinavia",
        "category": "Vũ khí cận chiến",
        "description": """
Kiếm Viking là loại kiếm hai lưỡi được sử dụng
bởi các chiến binh Bắc Âu.
""",
        "history": """
Kiếm Viking phát triển mạnh trong thời kỳ
người Viking mở rộng hoạt động thương mại,
thám hiểm và chiến tranh tại châu Âu.
""",
        "importance": "Là hiện vật quan trọng phản ánh văn hóa và xã hội Bắc Âu thời Viking.",
        "image": "Viking sword historical museum",
        "google": "Viking Sword museum"
    },
    {
        "name": "Kiếm Katana",
        "english": "Japanese Katana",
        "period": "Thời trung đại",
        "year": "Phát triển từ khoảng thế kỷ XII",
        "country": "Nhật Bản",
        "category": "Vũ khí cận chiến",
        "description": """
Katana là loại kiếm nổi tiếng của Nhật Bản,
có lưỡi cong và thường được gắn với tầng lớp Samurai.
""",
        "history": """
Katana phát triển qua nhiều thời kỳ lịch sử Nhật Bản.
Nó vừa là vũ khí vừa mang ý nghĩa văn hóa,
nghệ thuật và địa vị xã hội.
""",
        "importance": "Trở thành biểu tượng nổi bật của văn hóa Samurai Nhật Bản.",
        "image": "Japanese Katana sword museum",
        "google": "Japanese Katana historical sword"
    },
    {
        "name": "Nỏ châu Âu",
        "english": "European Crossbow",
        "period": "Thời trung đại",
        "year": "Phát triển mạnh từ thế kỷ XI",
        "country": "Châu Âu",
        "category": "Vũ khí tầm xa",
        "description": """
Nỏ châu Âu là vũ khí bắn tên sử dụng cơ cấu
cò và bộ phận giữ dây cung.
""",
        "history": """
Nỏ được sử dụng trong các cuộc xung đột
thời trung đại tại châu Âu và trở thành một
phần quan trọng của trang bị quân sự.
""",
        "importance": "Cho thấy sự chuyển đổi từ cung truyền thống sang các hệ thống cơ học.",
        "image": "Medieval European crossbow museum",
        "google": "Medieval Crossbow Europe"
    },
    {
        "name": "Đại bác",
        "english": "Cannon",
        "period": "Thời cận đại",
        "year": "Từ thế kỷ XIV",
        "country": "Trung Quốc, châu Âu",
        "category": "Pháo binh",
        "description": """
Đại bác là loại pháo sử dụng thuốc súng
để phóng đạn. Sự xuất hiện của đại bác
đã thay đổi đáng kể chiến tranh và công thành.
""",
        "history": """
Công nghệ pháo phát triển từ Trung Quốc,
sau đó lan rộng sang Trung Đông và châu Âu.
Đại bác dần trở thành thành phần quan trọng
trong quân đội và hải quân.
""",
        "importance": "Làm thay đổi kiến trúc thành lũy, chiến tranh hải quân và chiến thuật quân sự.",
        "image": "historical cannon artillery museum",
        "google": "Historical Cannon museum"
    },
    {
        "name": "Súng hỏa mai",
        "english": "Musket",
        "period": "Thời cận đại",
        "year": "Khoảng thế kỷ XVI–XIX",
        "country": "Châu Âu",
        "category": "Vũ khí cá nhân",
        "description": """
Súng hỏa mai là một loại súng dài sử dụng
thuốc súng và đạn rời.
""",
        "history": """
Súng hỏa mai từng là vũ khí phổ biến của bộ binh
trong nhiều quân đội châu Âu. Nó dần được thay thế
bởi những hệ thống súng hiện đại hơn.
""",
        "importance": "Góp phần làm thay đổi vai trò của bộ binh và chiến thuật trên chiến trường.",
        "image": "historical musket flintlock museum",
        "google": "Historical Flintlock Musket"
    },
    {
        "name": "Súng trường Lee-Enfield",
        "english": "Lee-Enfield Rifle",
        "period": "Chiến tranh thế giới",
        "year": "Ra đời năm 1895",
        "country": "Vương quốc Anh",
        "category": "Vũ khí cá nhân",
        "description": """
Lee-Enfield là dòng súng trường nổi tiếng
của quân đội Anh trong thế kỷ XX.
""",
        "history": """
Nó được sử dụng trong Chiến tranh thế giới
thứ nhất, thứ hai và nhiều cuộc xung đột
khác trong thế kỷ XX.
""",
        "importance": "Một trong những dòng súng trường tiêu biểu của quân đội Anh.",
        "image": "Lee Enfield rifle museum",
        "google": "Lee Enfield rifle historical"
    },
    {
        "name": "Súng máy Maxim",
        "english": "Maxim Gun",
        "period": "Thời cận đại",
        "year": "Ra đời năm 1884",
        "country": "Vương quốc Anh",
        "category": "Vũ khí tự động",
        "description": """
Maxim là một trong những súng máy tự động
thành công đầu tiên trong lịch sử.
""",
        "history": """
Súng máy Maxim có ảnh hưởng lớn đến chiến tranh
cuối thế kỷ XIX và đầu thế kỷ XX.
Nó được sử dụng trong nhiều cuộc chiến
và làm thay đổi chiến thuật bộ binh.
""",
        "importance": "Đánh dấu bước chuyển quan trọng trong lịch sử vũ khí tự động.",
        "image": "Maxim machine gun museum",
        "google": "Maxim Machine Gun historical"
    },
    {
        "name": "Súng trường Mosin-Nagant",
        "english": "Mosin Nagant",
        "period": "Chiến tranh thế giới",
        "year": "Ra đời năm 1891",
        "country": "Đế quốc Nga, Liên Xô",
        "category": "Vũ khí cá nhân",
        "description": """
Mosin-Nagant là dòng súng trường nổi tiếng
được sử dụng trong quân đội Nga và Liên Xô.
""",
        "history": """
Nó xuất hiện trong nhiều cuộc chiến lớn,
bao gồm Thế chiến thứ nhất và thứ hai.
""",
        "importance": "Một trong những dòng súng trường có ảnh hưởng lâu dài trong lịch sử quân sự.",
        "image": "Mosin Nagant rifle museum",
        "google": "Mosin Nagant historical rifle"
    },
    {
        "name": "Súng Thompson",
        "english": "Thompson Submachine Gun",
        "period": "Chiến tranh thế giới",
        "year": "Ra đời năm 1918",
        "country": "Hoa Kỳ",
        "category": "Vũ khí cá nhân",
        "description": """
Thompson là một dòng súng tiểu liên nổi tiếng
của Hoa Kỳ trong thế kỷ XX.
""",
        "history": """
Thompson được sử dụng trong một số giai đoạn
của Thế chiến thứ hai và trở thành biểu tượng
văn hóa đại chúng của thế kỷ XX.
""",
        "importance": "Là ví dụ tiêu biểu cho sự phát triển của súng tiểu liên.",
        "image": "Thompson submachine gun museum",
        "google": "Thompson Submachine Gun historical"
    },
    {
        "name": "Súng trường M1 Garand",
        "english": "M1 Garand",
        "period": "Chiến tranh thế giới",
        "year": "Đưa vào sử dụng năm 1936",
        "country": "Hoa Kỳ",
        "category": "Vũ khí cá nhân",
        "description": """
M1 Garand là súng trường bán tự động
được quân đội Hoa Kỳ sử dụng rộng rãi
trong Chiến tranh thế giới thứ hai.
""",
        "history": """
M1 Garand là một trong những súng trường
bán tự động tiêu biểu của thế kỷ XX.
""",
        "importance": "Thể hiện bước chuyển từ súng trường nạp đạn thủ công sang bán tự động.",
        "image": "M1 Garand rifle museum",
        "google": "M1 Garand World War 2"
    },
    {
        "name": "Xe tăng T-34",
        "english": "T-34 Tank",
        "period": "Chiến tranh thế giới",
        "year": "Ra đời năm 1940",
        "country": "Liên Xô",
        "category": "Thiết giáp",
        "description": """
T-34 là một trong những mẫu xe tăng nổi tiếng
nhất của Liên Xô trong Chiến tranh thế giới thứ hai.
""",
        "history": """
T-34 đóng vai trò quan trọng trong lực lượng
thiết giáp Liên Xô ở Mặt trận phía Đông.
""",
        "importance": "Trở thành biểu tượng của chiến tranh thiết giáp trong Thế chiến thứ hai.",
        "image": "Soviet T34 tank museum",
        "google": "T-34 Soviet tank historical"
    },
    {
        "name": "Máy bay Spitfire",
        "english": "Supermarine Spitfire",
        "period": "Chiến tranh thế giới",
        "year": "Ra đời năm 1936",
        "country": "Vương quốc Anh",
        "category": "Không quân",
        "description": """
Spitfire là máy bay tiêm kích nổi tiếng
của Không quân Hoàng gia Anh.
""",
        "history": """
Máy bay này có vai trò đáng chú ý
trong Trận chiến nước Anh năm 1940.
""",
        "importance": "Trở thành một biểu tượng của không quân Anh trong Thế chiến thứ hai.",
        "image": "Supermarine Spitfire aircraft museum",
        "google": "Supermarine Spitfire World War 2"
    },
    {
        "name": "Súng trường AK-47",
        "english": "AK-47",
        "period": "Thời hiện đại",
        "year": "Được thông qua năm 1949",
        "country": "Liên Xô",
        "category": "Vũ khí cá nhân",
        "description": """
AK-47 là dòng súng trường nổi tiếng do
Mikhail Kalashnikov thiết kế.
""",
        "history": """
AK-47 được đưa vào sử dụng trong quân đội
Liên Xô từ năm 1949 và sau đó phổ biến
tại nhiều quốc gia.
""",
        "importance": "Một trong những mẫu súng có ảnh hưởng lớn nhất trong lịch sử hiện đại.",
        "image": "AK47 rifle museum historical",
        "google": "AK47 historical rifle museum"
    },
    {
        "name": "Xe tăng Leopard 2",
        "english": "Leopard 2",
        "period": "Thời hiện đại",
        "year": "Đưa vào sử dụng năm 1979",
        "country": "Đức",
        "category": "Thiết giáp",
        "description": """
Leopard 2 là dòng xe tăng chiến đấu chủ lực
được phát triển tại Đức.
""",
        "history": """
Được phát triển trong Chiến tranh Lạnh,
Leopard 2 trở thành một trong những dòng
xe tăng hiện đại được sử dụng tại nhiều quốc gia.
""",
        "importance": "Đại diện cho sự phát triển của công nghệ thiết giáp hiện đại.",
        "image": "German Leopard 2 tank museum",
        "google": "Leopard 2 tank"
    }
]


# ==========================================
# 3. HÀM TÌM ẢNH GOOGLE
# ==========================================

def google_images(query):
    try:
        api_key = st.secrets.get("GOOGLE_API_KEY", "")
        search_id = st.secrets.get("GOOGLE_CX", "")

        if not api_key or not search_id:
            return []

        url = "https://www.googleapis.com/customsearch/v1"

        params = {
            "key": api_key,
            "cx": search_id,
            "q": query,
            "searchType": "image",
            "num": 10,
            "safe": "active"
        }

        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()

        data = response.json()

        return [
            {
                "url": item["link"],
                "source": item.get("image", {}).get(
                    "contextLink", ""
                ),
                "title": item.get("title", query)
            }
            for item in data.get("items", [])
        ]

    except Exception:
        return []


# ==========================================
# 4. HÀM TÌM ẢNH WIKIMEDIA DỰ PHÒNG
# ==========================================

@st.cache_data(ttl=86400)
def commons_images(query):
    try:
        url = "https://commons.wikimedia.org/w/api.php"

        params = {
            "action": "query",
            "format": "json",
            "generator": "search",
            "gsrsearch": "filetype:bitmap " + query,
            "gsrnamespace": 6,
            "gsrlimit": 8,
            "prop": "imageinfo",
            "iiprop": "url|extmetadata",
            "iiurlwidth": 900
        }

        response = requests.get(
            url,
            params=params,
            headers={"User-Agent": "WorldWeaponsHistory/1.0"},
            timeout=20
        )

        response.raise_for_status()

        pages = response.json().get(
            "query", {}
        ).get("pages", {})

        results = []

        for page in pages.values():
            info = page.get("imageinfo", [{}])[0]
            metadata = info.get("extmetadata", {})

            results.append({
                "url": info.get("thumburl", info.get("url", "")),
                "source": info.get("descriptionurl", ""),
                "title": page.get("title", ""),
                "license": metadata.get(
                    "LicenseShortName", {}
                ).get("value", "Kiểm tra giấy phép")
            })

        return results

    except Exception:
        return []


def get_images(weapon):
    images = google_images(weapon["google"])

    if images:
        return images, "Google Images"

    images = commons_images(weapon["image"])

    return images, "Wikimedia Commons"


# ==========================================
# 5. THANH ĐIỀU HƯỚNG
# ==========================================

st.sidebar.title("⚔️ WORLD WEAPONS")

page = st.sidebar.radio(
    "DANH MỤC",
    [
        "Trang chủ",
        "Kho vũ khí",
        "Lịch sử theo thời kỳ",
        "Phân loại vũ khí",
        "Giới thiệu"
    ]
)

st.sidebar.markdown("---")

st.sidebar.caption(
    "WORLD WEAPONS HISTORY © 2026"
)


# ==========================================
# 6. TRANG CHỦ
# ==========================================

if page == "Trang chủ":

    st.markdown("""
    <div class="hero">
        <h1>WORLD WEAPONS HISTORY</h1>
        <p>THE HISTORY OF WEAPONS THROUGH THE AGES</p>
        <p>
        Khám phá lịch sử vũ khí từ những nền văn minh
        cổ đại đến thế giới hiện đại.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("🔎 Tìm kiếm vũ khí")

    search = st.text_input(
        "Nhập tên vũ khí, quốc gia hoặc thời kỳ",
        placeholder="Ví dụ: Katana, AK-47, La Mã, Trung đại..."
    )

    if search:
        results = [
            w for w in WEAPONS
            if search.lower() in str(w).lower()
        ]

        st.write(f"Tìm thấy {len(results)} kết quả")

        for weapon in results:
            with st.expander(
                f"⚔️ {weapon['name']} – {weapon['english']}"
            ):
                st.write(weapon["description"])
                st.write("Thời kỳ:", weapon["period"])
                st.write("Quốc gia:", weapon["country"])

                st.link_button(
                    "Tìm hình ảnh trên Google",
                    "https://www.google.com/search?tbm=isch&q="
                    + urllib.parse.quote(weapon["google"])
                )

    st.markdown("---")

    st.subheader("📜 Các thời kỳ lịch sử")

    periods = [
        ("Thời cổ đại", "Ancient Weapons",
         "Từ vũ khí đá, đồng đến sắt."),
        ("Thời trung đại", "Medieval Weapons",
         "Kiếm, cung, nỏ và các loại vũ khí công thành."),
        ("Thời cận đại", "Early Modern Weapons",
         "Sự phát triển của thuốc súng, súng hỏa mai và đại bác."),
        ("Chiến tranh thế giới", "World War Weapons",
         "Xe tăng, máy bay, súng trường và pháo binh."),
        ("Thời hiện đại", "Modern Weapons",
         "Công nghệ quân sự và các hệ thống vũ khí hiện đại.")
    ]

    cols = st.columns(3)

    for i, (name, eng, desc) in enumerate(periods):
        with cols[i % 3]:
            st.markdown(
                f"""
                <div class="weapon-card">
                    <h3>{name}</h3>
                    <p>{eng}</p>
                    <p>{desc}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("---")

    st.subheader("⭐ Một số vũ khí tiêu biểu")

    featured = [
        WEAPONS[4],
        WEAPONS[12],
        WEAPONS[15]
    ]

    cols = st.columns(3)

    for col, weapon in zip(cols, featured):
        with col:
            st.markdown(f"### {weapon['name']}")
            images, source_name = get_images(weapon)

            if images:
                st.image(
                    [x["url"] for x in images[:3]],
                    use_container_width=True
                )
                st.caption(f"Nguồn ảnh: {source_name}")
            else:
                st.info("Chưa tải được hình ảnh.")

            st.write(weapon["period"])
            st.write(weapon["country"])


# ==========================================
# 7. KHO VŨ KHÍ
# ==========================================

elif page == "Kho vũ khí":

    st.title("⚔️ KHO VŨ KHÍ THẾ GIỚI")

    st.write(
        "Khám phá các loại vũ khí qua nhiều nền văn minh "
        "và thời kỳ lịch sử."
    )

    keyword = st.text_input(
        "🔎 Tìm kiếm trong kho vũ khí",
        placeholder="Tên vũ khí, tiếng Anh, quốc gia..."
    )

    all_periods = ["Tất cả"] + sorted(
        set(w["period"] for w in WEAPONS)
    )

    all_categories = ["Tất cả"] + sorted(
        set(w["category"] for w in WEAPONS)
    )

    c1, c2 = st.columns(2)

    with c1:
        selected_period = st.selectbox(
            "Lọc theo thời kỳ", all_periods
        )

    with c2:
        selected_category = st.selectbox(
            "Lọc theo loại vũ khí", all_categories
        )

    filtered = []

    for weapon in WEAPONS:

        match_keyword = (
            not keyword
            or keyword.lower() in str(weapon).lower()
        )

        match_period = (
            selected_period == "Tất cả"
            or weapon["period"] == selected_period
        )

        match_category = (
            selected_category == "Tất cả"
            or weapon["category"] == selected_category
        )

        if match_keyword and match_period and match_category:
            filtered.append(weapon)

    st.markdown(f"### Có {len(filtered)} loại vũ khí")

    for i in range(0, len(filtered), 2):

        cols = st.columns(2)

        for j, col in enumerate(cols):

            if i + j >= len(filtered):
                continue

            weapon = filtered[i + j]

            with col:

                st.markdown(
                    f"## {weapon['name']}"
                )

                st.caption(
                    weapon["english"] + " | " +
                    weapon["period"]
                )

                images, source_name = get_images(weapon)

                if images:
                    st.image(
                        [x["url"] for x in images[:4]],
                        use_container_width=True
                    )

                    st.caption(
                        f"Nguồn ảnh: {source_name}"
                    )

                else:
                    st.warning(
                        "Không tải được ảnh. "
                        "Hãy mở Google Images để xem."
                    )

                st.write("**Niên đại:**", weapon["year"])
                st.write("**Quốc gia:**", weapon["country"])
                st.write("**Phân loại:**", weapon["category"])

                with st.expander("Xem lịch sử và thông tin"):

                    st.write("### Mô tả")
                    st.write(weapon["description"])

                    st.write("### Lịch sử")
                    st.write(weapon["history"])

                    st.write("### Ý nghĩa lịch sử")
                    st.write(weapon["importance"])

                    st.link_button(
                        "🔍 Xem thêm hình ảnh Google",
                        "https://www.google.com/search?tbm=isch&q="
                        + urllib.parse.quote(weapon["google"])
                    )

                    if images:
                        for img in images:
                            if img.get("source"):
                                st.markdown(
                                    f"[Xem nguồn ảnh: {img['title']}]"
                                    f"({img['source']})"
                                )

                st.markdown("---")


# ==========================================
# 8. LỊCH SỬ THEO THỜI KỲ
# ==========================================

elif page == "Lịch sử theo thời kỳ":

    st.title("📜 LỊCH SỬ VŨ KHÍ QUA CÁC THỜI ĐẠI")

    historical_periods = {
        "Thời cổ đại": {
            "time": "Trước thế kỷ V",
            "description": """
            Con người ban đầu sử dụng đá, gỗ và xương.
            Sau đó, sự phát triển của kỹ thuật luyện kim
            tạo ra vũ khí bằng đồng và sắt.

            Những nền văn minh Ai Cập, Lưỡng Hà, Hy Lạp,
            La Mã và Trung Hoa đều có những đóng góp
            quan trọng cho lịch sử quân sự.
            """,
            "keywords": ["Kiếm đồng", "Kiếm La Mã Gladius", "Nỏ Trung Hoa"]
        },

        "Thời trung đại": {
            "time": "Thế kỷ V–XV",
            "description": """
            Vũ khí cận chiến và tầm xa tiếp tục phát triển.
            Kiếm, cung, nỏ, giáo và các thiết bị công thành
            được sử dụng rộng rãi.

            Các nền văn minh châu Âu và châu Á
            phát triển những truyền thống vũ khí riêng.
            """,
            "keywords": ["Kiếm Viking", "Kiếm Katana", "Nỏ châu Âu"]
        },

        "Thời cận đại": {
            "time": "Thế kỷ XV–XIX",
            "description": """
            Thuốc súng và pháo binh làm thay đổi
            chiến tranh trên bộ và trên biển.

            Súng hỏa mai dần trở thành vũ khí quan trọng
            của bộ binh trong nhiều quân đội.
            """,
            "keywords": ["Đại bác", "Súng hỏa mai", "Súng máy Maxim"]
        },

        "Chiến tranh thế giới": {
            "time": "1914–1945",
            "description": """
            Hai cuộc chiến tranh thế giới thúc đẩy
            sự phát triển mạnh mẽ của công nghiệp quân sự.

            Xe tăng, máy bay, súng máy, tàu chiến
            và nhiều loại vũ khí khác đã thay đổi
            quy mô và tính chất của chiến tranh.
            """,
            "keywords": [
                "Súng trường Lee-Enfield",
                "Súng trường Mosin-Nagant",
                "Súng Thompson",
                "Súng trường M1 Garand",
                "Xe tăng T-34",
                "Máy bay Spitfire"
            ]
        },

        "Thời hiện đại": {
            "time": "1945–nay",
            "description": """
            Công nghệ điện tử, vật liệu mới, vệ tinh,
            hệ thống cảm biến và tự động hóa đã làm
            thay đổi đáng kể công nghệ quân sự.

            Vũ khí hiện đại ngày càng gắn với các hệ thống
            thông tin và công nghệ cao.
            """,
            "keywords": ["Súng trường AK-47", "Xe tăng Leopard 2"]
        }
    }

    selected = st.selectbox(
        "Chọn thời kỳ muốn tìm hiểu",
        list(historical_periods.keys())
    )

    data = historical_periods[selected]

    st.markdown(f"## {selected}")
    st.subheader(data["time"])
    st.write(data["description"])

    st.markdown("---")
    st.subheader("Các vũ khí tiêu biểu")

    selected_weapons = [
        w for w in WEAPONS
        if w["name"] in data["keywords"]
    ]

    for weapon in selected_weapons:

        with st.expander(
            f"⚔️ {weapon['name']} ({weapon['year']})"
        ):

            images, source_name = get_images(weapon)

            if images:
                st.image(
                    [x["url"] for x in images[:4]],
                    use_container_width=True
                )

            st.write(weapon["description"])
            st.write(weapon["history"])
            st.write("Quốc gia:", weapon["country"])


# ==========================================
# 9. PHÂN LOẠI VŨ KHÍ
# ==========================================

elif page == "Phân loại vũ khí":

    st.title("🛡️ PHÂN LOẠI VŨ KHÍ")

    categories = {
        "Vũ khí cận chiến": "Kiếm, giáo và các công cụ chiến đấu ở cự ly gần.",
        "Vũ khí tầm xa": "Cung, nỏ và các hệ thống phóng vật thể.",
        "Vũ khí cá nhân": "Các loại súng được thiết kế cho cá nhân sử dụng.",
        "Vũ khí tự động": "Các loại vũ khí có cơ cấu tự động.",
        "Pháo binh": "Các hệ thống pháo được sử dụng trong quân sự.",
        "Thiết giáp": "Xe tăng và các phương tiện chiến đấu bọc thép.",
        "Không quân": "Máy bay quân sự và các phương tiện trên không."
    }

    for category, description in categories.items():

        st.markdown(f"## {category}")
        st.write(description)

        items = [
            w for w in WEAPONS
            if w["category"] == category
        ]

        cols = st.columns(3)

        for i, weapon in enumerate(items):

            with cols[i % 3]:

                st.markdown(f"### {weapon['name']}")

                images, source_name = get_images(weapon)

                if images:
                    st.image(
                        images[0]["url"],
                        use_container_width=True
                    )

                st.caption(weapon["period"])
                st.write(weapon["country"])

        st.markdown("---")


# ==========================================
# 10. GIỚI THIỆU
# ==========================================

elif page == "Giới thiệu":

    st.title("🌍 WORLD WEAPONS HISTORY")

    st.write("""
    World Weapons History là một trang web giáo dục
    nhằm giới thiệu lịch sử phát triển của vũ khí
    qua các nền văn minh và thời kỳ.

    Website tập trung vào:

    - Lịch sử hình thành của từng loại vũ khí.
    - Quốc gia và nền văn minh phát triển chúng.
    - Sự thay đổi của công nghệ quân sự.
    - Vai trò của vũ khí trong các cuộc chiến.
    - Hình ảnh hiện vật và tư liệu lịch sử.

    Nội dung mang tính chất lịch sử và giáo dục,
    không phải hướng dẫn chế tạo hoặc sử dụng vũ khí.
    """)

    st.markdown("---")

    st.subheader("Nguồn tham khảo hình ảnh")

    st.markdown("""
    - [Google Images](https://images.google.com/)
    - [Wikimedia Commons](https://commons.wikimedia.org/)
    - [Imperial War Museums](https://www.iwm.org.uk/)
    - [The Metropolitan Museum of Art](https://www.metmuseum.org/)
    - [Royal Armouries](https://royalarmouries.org/)
    """)

    st.caption(
        "Lưu ý: Hình ảnh tìm được cần kiểm tra giấy phép "
        "và điều kiện sử dụng trước khi xuất bản website."
    )

# ==========================================
# END
# ==========================================
