import flet as ft
import duckdb
import os

# ----------------------------------------------------
# 1. DuckDB 경로 수정 (DBeaver 연동 경로와 완벽 일치)
# ----------------------------------------------------
# 사용자의 고정 절대 경로를 사용하여 DBeaver와 정확히 한 파일로 소통합니다.
db_path = r'C:\db\db_homework\naruto.db'

# 폴더가 없을 경우 생성하는 안전장치
db_dir = os.path.dirname(db_path)
if not os.path.exists(db_dir):
    os.makedirs(db_dir)

conn = duckdb.connect(database=db_path)

# ----------------------------------------------------
# [수정] 26명 전원 실제 JPG 파일명 매핑 및 기존 오타 데이터 수정
# ----------------------------------------------------

# village 테이블 생성 (규격/미학 요건용 이미지 컬럼 추가)
conn.execute("""
    CREATE TABLE IF NOT EXISTS village (
        Ninja_id INTEGER PRIMARY KEY,
        Ninja_name VARCHAR,
        Ninja_rank VARCHAR,
        physical INTEGER,
        Ninja_img VARCHAR
    );
""")

# 폴더에 있는 실제 파일 이름과 100% 동일하게 매핑
if conn.execute("SELECT COUNT(*) FROM village").fetchone()[0] == 0:
    conn.execute("INSERT INTO village VALUES (1001, '센주 츠나데', '호카게', 163, 'tsunadejpg.jpg');") # 폴더명 반영
    conn.execute("INSERT INTO village VALUES (1002, '지라이야', '전설의 3닌자', 191, 'jiraiya.jpg');")
    conn.execute("INSERT INTO village VALUES (2001, '하타케 카카시', '상급닌자', 181, 'kakashi.jpg');")
    conn.execute("INSERT INTO village VALUES (2002, '마이트 가이', '상급닌자', 184, 'gai.jpg');")
    conn.execute("INSERT INTO village VALUES (2003, '사루토비 아스마', '상급닌자', 191, 'asma.jpg');")
    conn.execute("INSERT INTO village VALUES (2004, '유히 쿠레나이', '상급닌자', 169, 'kurenai.jpg');")
    conn.execute("INSERT INTO village VALUES (2005, '야마토', '상급닌자', 178, 'yamato.jpg');") # 야마토 사진이 없는 경우 기본 이미지
    conn.execute("INSERT INTO village VALUES (2006, '우치하 이타치', '탈주닌자', 178, 'itachi.jpg');")
    conn.execute("INSERT INTO village VALUES (2007, '모리노 이비키', '특별상급닌자', 193, 'ibiki.jpg');")
    conn.execute("INSERT INTO village VALUES (2008, '야만나카 이노이치', '상급닌자', 180, 'inoichi.jpg');")
    conn.execute("INSERT INTO village VALUES (2009, '나라 시카쿠', '상급닌자', 175, 'shikagujpg.jpg');") # 폴더명 반영
    conn.execute("INSERT INTO village VALUES (2010, '아키미치 쵸자', '상급닌자', 183, 'choja.jpg');")
    conn.execute("INSERT INTO village VALUES (3001, '나라 시카마루', '중급닌자', 170, 'shikamaru.jpg');")
    conn.execute("INSERT INTO village VALUES (3002, '우미노 이루카', '중급닌자', 178, 'iruka.jpg');")
    conn.execute("INSERT INTO village VALUES (3003, '휴가 네지', '중급닌자', 172, 'neji.jpg');")
    conn.execute("INSERT INTO village VALUES (3004, '텐텐', '중급닌자', 164, 'tenten.jpg');")
    conn.execute("INSERT INTO village VALUES (3005, '록 리', '중급닌자', 172, 'rocklee.jpg');")
    conn.execute("INSERT INTO village VALUES (4001, '우즈마키 나루토', '하급닌자', 166, 'naruto.jpg');")
    conn.execute("INSERT INTO village VALUES (4002, '우치하 사스케', '하급닌자', 168, 'sasuke.jpg');")
    conn.execute("INSERT INTO village VALUES (4003, '하루노 사쿠라', '하급닌자', 161, 'sakura.jpg');")
    conn.execute("INSERT INTO village VALUES (4004, '야만나카 이노', '하급닌자', 162, 'ino.jpg');")
    conn.execute("INSERT INTO village VALUES (4005, '아키미치 쵸지', '하급닌자', 172, 'choji.jpg');")
    conn.execute("INSERT INTO village VALUES (4006, '휴가 히나타', '하급닌자', 160, 'hinata.jpg');")
    conn.execute("INSERT INTO village VALUES (4007, '이누즈카 키바', '하급닌자', 169, 'kiba.jpg');")
    conn.execute("INSERT INTO village VALUES (4008, '아부라메 시노', '하급닌자', 175, 'sino.jpg');")
    conn.execute("INSERT INTO village VALUES (4009, '사이', '하급닌자', 172, 'sai.jpg');")

# property 테이블 생성 및 초기화
conn.execute("CREATE TABLE IF NOT EXISTS property (Property_id INTEGER PRIMARY KEY, Ninja_id INTEGER, Property VARCHAR);")
if conn.execute("SELECT COUNT(*) FROM property").fetchone()[0] == 0:
    conn.execute("INSERT INTO property VALUES (501, 1001, '물 (수둔)');")
    conn.execute("INSERT INTO property VALUES (503, 1002, '불 (화둔)');")
    conn.execute("INSERT INTO property VALUES (507, 2001, '번개 (뇌둔)');")
    conn.execute("INSERT INTO property VALUES (508, 2001, '땅 (토둔)');")
    conn.execute("INSERT INTO property VALUES (509, 2001, '물 (수둔)');")
    conn.execute("INSERT INTO property VALUES (510, 2001, '불 (화둔)');")
    conn.execute("INSERT INTO property VALUES (511, 2001, '바람 (풍둔)');")
    conn.execute("INSERT INTO property VALUES (512, 2002, '체술 (불타는 청춘)');")
    conn.execute("INSERT INTO property VALUES (513, 2003, '바람 (풍둔)');")
    conn.execute("INSERT INTO property VALUES (514, 2003, '불 (화둔)');")
    conn.execute("INSERT INTO property VALUES (515, 2004, '환술 (음둔)');")
    conn.execute("INSERT INTO property VALUES (516, 2005, '나무 (목둔)');")
    conn.execute("INSERT INTO property VALUES (517, 2006, '불 (화둔)');")
    conn.execute("INSERT INTO property VALUES (518, 2006, '물 (수둔)');")
    conn.execute("INSERT INTO property VALUES (519, 2007, '고문 (음둔)');")
    conn.execute("INSERT INTO property VALUES (520, 2008, '정신 (양둔)');")
    conn.execute("INSERT INTO property VALUES (521, 2009, '그림자 (음둔)');")
    conn.execute("INSERT INTO property VALUES (522, 2010, '배가 (양둔)');") # 쵸자 오타 ID(200 -> 2010) 통합 수정
    conn.execute("INSERT INTO property VALUES (523, 3001, '그림자 (음둔)');")
    conn.execute("INSERT INTO property VALUES (524, 3002, '물 (수둔)');")
    conn.execute("INSERT INTO property VALUES (525, 3003, '체술 (유권)');")
    conn.execute("INSERT INTO property VALUES (526, 3004, '공간 (시공간)');")
    conn.execute("INSERT INTO property VALUES (527, 3005, '체술 (팔문둔갑)');")
    conn.execute("INSERT INTO property VALUES (528, 4001, '바람 (풍둔)');")
    conn.execute("INSERT INTO property VALUES (529, 4002, '번개 (뇌둔)');")
    conn.execute("INSERT INTO property VALUES (530, 4002, '불 (화둔)');")
    conn.execute("INSERT INTO property VALUES (531, 4003, '의료 (양둔)');")
    conn.execute("INSERT INTO property VALUES (532, 4004, '정신 (양둔)');")
    conn.execute("INSERT INTO property VALUES (533, 4005, '배가 (양둔)');")
    conn.execute("INSERT INTO property VALUES (534, 4006, '체술 (유권)');")
    conn.execute("INSERT INTO property VALUES (535, 4007, '의수 (체술)');")
    conn.execute("INSERT INTO property VALUES (536, 4008, '비술 (기괴충)');")
    conn.execute("INSERT INTO property VALUES (537, 4009, '묵즙 (초수위화)');")

# skill 테이블 생성 및 초기화
conn.execute("CREATE TABLE IF NOT EXISTS skill (ninja_skill VARCHAR, Ninja_id INTEGER, Property_id INTEGER, dangerous VARCHAR);")
if conn.execute("SELECT COUNT(*) FROM skill").fetchone()[0] == 0:
    conn.execute("INSERT INTO skill VALUES ('괴력 펀치', 1001, NULL, '상');")
    conn.execute("INSERT INTO skill VALUES ('창조재생', 1001, NULL, '최상');")
    conn.execute("INSERT INTO skill VALUES ('화둔 두꺼비 유염탄', 1002, 503, '상');")
    conn.execute("INSERT INTO skill VALUES ('토둔 황천늪', 1002, 504, '중');")
    conn.execute("INSERT INTO skill VALUES ('선법 대옥나선환', 1002, 505, '최상');")
    conn.execute("INSERT INTO skill VALUES ('뇌절 (치도리)', 2001, 507, '상');")
    conn.execute("INSERT INTO skill VALUES ('상대기술을 복사', 2001, 507, '최상');")
    conn.execute("INSERT INTO skill VALUES ('아침 공작', 2002, 512, '상');")
    conn.execute("INSERT INTO skill VALUES ('점심 호랑이', 2002, 512, '최상');")
    conn.execute("INSERT INTO skill VALUES ('밤 가이', 2002, 512, '최상');")
    conn.execute("INSERT INTO skill VALUES ('비연 (차크라 나이프)', 2003, 513, '중');")
    conn.execute("INSERT INTO skill VALUES ('화둔 회적타', 2003, 514, '상');")
    conn.execute("INSERT INTO skill VALUES ('마환 수박살의 술', 2004, 515, '중');")
    conn.execute("INSERT INTO skill VALUES ('목둔 수계수탄의 술', 2005, 516, '중');")
    conn.execute("INSERT INTO skill VALUES ('화둔 봉선화의 술', 2006, 517, '중');")
    conn.execute("INSERT INTO skill VALUES ('통라장', 2007, 519, '중');")
    conn.execute("INSERT INTO skill VALUES ('그림자 목조르기의 술', 2009, 521, '상');")
    conn.execute("INSERT INTO skill VALUES ('부분 배가의 술', 2010, 522, '중');") # 쵸자 오타 ID 통합 수정
    conn.execute("INSERT INTO skill VALUES ('초 배가의 술', 2010, 522, '상');")  # 쵸자 오타 ID 통합 수정
    conn.execute("INSERT INTO skill VALUES ('그림자 묶기의 술', 3001, 523, '중');")
    conn.execute("INSERT INTO skill VALUES ('결계법진', 3002, NULL, '중');")
    conn.execute("INSERT INTO skill VALUES ('팔괘 64장', 3003, 525, '상');")
    conn.execute("INSERT INTO skill VALUES ('팔괘장 회천', 3003, 525, '상');")
    conn.execute("INSERT INTO skill VALUES ('조구 천쇄', 3004, 526, '중');")
    conn.execute("INSERT INTO skill VALUES ('연화 1호', 3005, 527, '중');")
    conn.execute("INSERT INTO skill VALUES ('팔문둔갑의 진 (제5 두문)', 3005, 527, '상');")
    conn.execute("INSERT INTO skill VALUES ('그림자 분신의 술', 4001, NULL, '중');")
    conn.execute("INSERT INTO skill VALUES ('나선환', 4001, NULL, '상');")
    conn.execute("INSERT INTO skill VALUES ('풍둔 나선수리검', 4001, 528, '최상');")
    conn.execute("INSERT INTO skill VALUES ('화둔 호화구의 술', 4002, 530, '중');")
    conn.execute("INSERT INTO skill VALUES ('치도리', 4002, 529, '상');")
    conn.execute("INSERT INTO skill VALUES ('기린', 4002, 529, '최상');")
    conn.execute("INSERT INTO skill VALUES ('의료인술 (세환의 술)', 4003, 531, '하');")
    conn.execute("INSERT INTO skill VALUES ('앵화충 (괴력)', 4003, NULL, '상');")
    conn.execute("INSERT INTO skill VALUES ('심전신의 술', 4004, 532, '중');")
    conn.execute("INSERT INTO skill VALUES ('육탄전차', 4005, 533, '중');")
    conn.execute("INSERT INTO skill VALUES ('초 나비 배가의 술', 4005, 533, '상');")
    conn.execute("INSERT INTO skill VALUES ('팔괘 공장', 4006, 534, '중');")
    conn.execute("INSERT INTO skill VALUES ('유보 쌍사권', 4006, 534, '상');")
    conn.execute("INSERT INTO skill VALUES ('아통아', 4007, 535, '중');")
    conn.execute("INSERT INTO skill VALUES ('비술 벌레 방진', 4008, 536, '중');")
    conn.execute("INSERT INTO skill VALUES ('초수위화 (인수)', 4009, 537, '중');")

# ----------------------------------------------------
# 2. Flet 애플리케이션 메인 UI
# ----------------------------------------------------
def main(page: ft.Page):
    # 1. 창 설정을 먼저 입력합니다.
    page.title = "나뭇잎마을 부수기"
    page.theme_mode = ft.ThemeMode.DARK
    page.window_width = 1200
    page.window_height = 850
    page.padding = 20
    
    # 🔥 [중요] 설정을 마친 후, 아래 코드를 생성하기 전에 즉시 화면을 한 번 업데이트합니다!
    page.update() 
    
    # ... 이 뒤에 기존 코드들 (DB 연결, 함수 정의 등) ...

    # --- [상단 멀티 조건 검색 필드] ---
    name_input = ft.TextField(label="닌자 이름 또는 ID", hint_text="예: 카카시, 4001", expand=1)
    property_input = ft.TextField(label="보유 속성", hint_text="예: 수둔, 풍둔", expand=1)
    skill_input = ft.TextField(label="사용 기술 / 위험도", hint_text="예: 나선환, 최상", expand=1)

    # --- [좌측 데이터 행정 관리 조작 필드 (CRUD 기능성 보장)] ---
    crud_id = ft.TextField(label="닌자 고유 ID (숫자)", hint_text="예: 5001", width=210)
    crud_name = ft.TextField(label="닌자 이름", hint_text="예: 미나토", width=210)
    crud_rank = ft.Dropdown(
        label="계급 선택",
        options=[
            ft.dropdown.Option("호카게"), ft.dropdown.Option("상급닌자"),
            ft.dropdown.Option("중급닌자"), ft.dropdown.Option("하급닌자"), ft.dropdown.Option("탈주닌자")
        ], width=210
    )
    crud_physical = ft.TextField(label="신체 정보 (키 cm)", hint_text="예: 179", width=210)
    crud_img = ft.TextField(label="이미지 파일명 (JPG 가능)", hint_text="예: naruto.jpg", value="naruto.jpg", width=210)

    status_text = ft.Text("", color="cyan400", size=14)
    ninja_list_area = ft.Column(scroll=ft.ScrollMode.AUTO, expand=True, spacing=15)

    # ----------------------------------------------------
    # [R] Read: 데이터 다중 테이블 JOIN 조건부 조회 및 카드 출력
    # ----------------------------------------------------
    def render_ninja_cards():
        ninja_list_area.controls.clear()
        
        q_name = name_input.value.strip()
        q_prop = property_input.value.strip()
        q_skill = skill_input.value.strip()
        
        # 설계 규격: 테이블 3개 이상 사용 및 LEFT JOIN 연산 수행
        sql = """
            SELECT DISTINCT v.Ninja_id, v.Ninja_name, v.Ninja_rank, v.physical, v.Ninja_img 
            FROM village v
            LEFT JOIN property p ON v.Ninja_id = p.Ninja_id
            LEFT JOIN skill s ON v.Ninja_id = s.Ninja_id
            WHERE 1=1
        """
        params = []
        
        if q_name:
            if q_name.isdigit():
                sql += " AND v.Ninja_id = ?"
                params.append(int(q_name))
            else:
                sql += " AND (v.Ninja_name LIKE ? OR v.Ninja_rank LIKE ?)"
                params.extend([f"%{q_name}%", f"%{q_name}%"])
                
        if q_prop:
            sql += " AND p.Property LIKE ?"
            params.append(f"%{q_prop}%")
            
        if q_skill:
            sql += " AND (s.ninja_skill LIKE ? OR s.dangerous LIKE ?)"
            params.extend([f"%{q_skill}%", f"%{q_skill}%"])
            
        sql += " ORDER BY v.Ninja_id ASC"
        
        ninja_results = conn.execute(sql, params).fetchall()
        
        if not ninja_results:
            status_text.value = "⚠️ 조건에 부합하는 닌자가 명부에 없습니다."
            status_text.color = "amber400"
            page.update()
            return

        for ninja in ninja_results:
            n_id, n_name, n_rank, n_physical, n_img = ninja
            
            p_rows = conn.execute("SELECT Property FROM property WHERE Ninja_id = ?", [n_id]).fetchall()
            p_str = ", ".join([row[0] for row in p_rows]) if p_rows else "보유 속성 없음"
            
            s_rows = conn.execute("SELECT ninja_skill, dangerous FROM skill WHERE Ninja_id = ?", [n_id]).fetchall()
            s_str = ", ".join([f"{row[0]}(위험도:{row[1]})" for row in s_rows]) if s_rows else "등록된 기술 없음"
            
            # 미학 요건: 로컬 assets의 JPG/PNG 파일을 상대 경로 이미지 태그로 바인딩
            img_path = f"/{n_img}" if n_img else "/naruto.jpg"

            ninja_card = ft.Card(
                content=ft.Container(
                    padding=15,
                    content=ft.Row([
                        # 미학적 UI 요소: 프로필 이미지 배치 라운딩 처리
                        ft.Container(
                            content=ft.Image(
                                 src=img_path,
                                    width=90,
                                    height=110,
                                    fit=ft.BoxFit.COVER,    #  ft.BoxFit.COVER 로 변경!
                                    border_radius=8,
                                ),
                              margin=ft.Margin(0, 0, 15, 0)
                        ),
                        ft.Column([
                            ft.Row([
                                ft.Text(f"👤 {n_name}", size=18, weight=ft.FontWeight.BOLD, color="blue200"),
                                ft.Text(f"계급: {n_rank} | ID: {n_id}", size=12, color="grey400")
                            ], spacing=20),
                            ft.Divider(height=5, color="transparent"),
                            ft.Text(f"📏 신체 정보 (키): {n_physical} cm", size=13),
                            ft.Text(f"🔥 보유 속성: {p_str}", color="orange200", size=13),
                            ft.Text(f"⚡ 사용 기술: {s_str}", color="green200", size=13),
                        ], expand=True)
                    ], alignment=ft.MainAxisAlignment.START, vertical_alignment=ft.CrossAxisAlignment.CENTER)
                )
            )
            ninja_list_area.controls.append(ninja_card)
            
        page.update()

    # ----------------------------------------------------
    # [C/U/D] 신뢰성 기능군 (Insert, Update, Delete)
    # ----------------------------------------------------
    def create_ninja(e):
        if not crud_id.value or not crud_name.value or not crud_rank.value:
            status_text.value = "❌ 오류: ID, 이름, 계급은 필수 입력 항목입니다."
            status_text.color = "red400"
            page.update()
            return
        try:
            conn.execute("INSERT INTO village VALUES (?, ?, ?, ?, ?);", 
                         [int(crud_id.value), crud_name.value, crud_rank.value, int(crud_physical.value or 0), crud_img.value.strip()])
            status_text.value = f"✅ 등록 성공: '{crud_name.value}' 닌자가 데이터베이스에 실시간 기록되었습니다!"
            status_text.color = "green400"
            clear_crud_inputs()
            render_ninja_cards()
        except Exception as ex:
            status_text.value = f"❌ DB 쓰기 제약 오류: {ex}"
            status_text.color = "red400"
            page.update()

    def update_ninja(e):
        if not crud_id.value:
            status_text.value = "❌ 오류: 수정을 진행할 대상의 고유 ID가 비어있습니다."
            status_text.color = "red400"
            page.update()
            return
        
        exists = conn.execute("SELECT COUNT(*) FROM village WHERE Ninja_id = ?", [int(crud_id.value)]).fetchone()[0]
        if not exists:
            status_text.value = "❌ 오류: 존재하지 않는 호적 번호(ID)입니다."
            status_text.color = "red400"
            page.update()
            return

        if crud_name.value:
            conn.execute("UPDATE village SET Ninja_name = ? WHERE Ninja_id = ?", [crud_name.value, int(crud_id.value)])
        if crud_rank.value:
            conn.execute("UPDATE village SET Ninja_rank = ? WHERE Ninja_id = ?", [crud_rank.value, int(crud_id.value)])
        if crud_physical.value:
            conn.execute("UPDATE village SET physical = ? WHERE Ninja_id = ?", [int(crud_physical.value), int(crud_id.value)])
        if crud_img.value:
            conn.execute("UPDATE village SET Ninja_img = ? WHERE Ninja_id = ?", [crud_img.value.strip(), int(crud_id.value)])

        status_text.value = f"🔄 갱신 완료: ID {crud_id.value}번 데이터가 성공적으로 덮어써졌습니다."
        status_text.color = "amber400"
        clear_crud_inputs()
        render_ninja_cards()

    def delete_ninja(e):
        if not crud_id.value:
            status_text.value = "❌ 오류: 삭제 대상 고유 ID가 누락되었습니다."
            status_text.color = "red400"
            page.update()
            return

        exists = conn.execute("SELECT COUNT(*) FROM village WHERE Ninja_id = ?", [int(crud_id.value)]).fetchone()[0]
        if not exists:
            status_text.value = "❌ 오류: 명부에 없는 번호입니다."
            status_text.color = "red400"
            page.update()
            return

        conn.execute("DELETE FROM village WHERE Ninja_id = ?;", [int(crud_id.value)])
        status_text.value = f"🗑️ 제명 완료: ID {crud_id.value}번 데이터가 소멸되었습니다."
        status_text.color = "red400"
        clear_crud_inputs()
        render_ninja_cards()

    def clear_crud_inputs():
        crud_id.value = ""
        crud_name.value = ""
        crud_rank.value = None
        crud_physical.value = ""
        crud_img.value = "naruto.jpg"

    def search_click(e):
        status_text.value = ""
        render_ninja_cards()

    def reset_click(e):
        name_input.value = ""
        property_input.value = ""
        skill_input.value = ""
        status_text.value = "🔄 전체 스캔 모드로 동기화되었습니다."
        status_text.color = "cyan400"
        render_ninja_cards()

    # ----------------------------------------------------
    # 3. 레이아웃 배치 전개
    # ----------------------------------------------------
    crud_panel = ft.Container(
        content=ft.Column([
            ft.Text("🥷 실시간 인사 행정 (CRUD)", size=16, weight=ft.FontWeight.BOLD, color="cyan200"),
            crud_id, crud_name, crud_rank, crud_physical, crud_img,
            ft.Divider(height=10),
            ft.ElevatedButton("➕ 신규 등록 (C)", on_click=create_ninja, bgcolor="green-700", color="white", width=210),
            ft.ElevatedButton("🔄 정보 수정 (U)", on_click=update_ninja, bgcolor="amber-700", color="white", width=210),
            ft.ElevatedButton("🗑️ 명부 제명 (D)", on_click=delete_ninja, bgcolor="red-700", color="white", width=210),
        ], spacing=10),
        padding=15,
        bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
        border_radius=10,
        width=240
    )

    right_display_panel = ft.Column([
        ft.Row([name_input, property_input, skill_input], spacing=10),
        ft.Row([
            ft.ElevatedButton("🔍 조건 검색", icon="search", on_click=search_click, height=45, bgcolor="blue700", color="white"),
            ft.OutlinedButton("🔄 초기화 (전체보기)", on_click=reset_click, height=45),
        ], alignment=ft.MainAxisAlignment.END, spacing=10),
        ft.Divider(height=10),
        status_text,
        ft.Text("📜 나뭇잎마을 데이터베이스 조회 현황 (Read)", size=14, color="grey400"),
        ninja_list_area
    ], expand=True)

    page.add(
        ft.Column([
            ft.Row([
                ft.Icon(ft.Icons.STORAGE, color="cyan400", size=32),
                ft.Text("나뭇잎마을부수기", size=24, weight=ft.FontWeight.BOLD),
            ], alignment=ft.MainAxisAlignment.CENTER),
            ft.Divider(height=15),
            ft.Row([
                crud_panel,            
                right_display_panel    
            ], alignment=ft.MainAxisAlignment.START, vertical_alignment=ft.CrossAxisAlignment.START, expand=True)
        ], expand=True)
    )
    
    render_ninja_cards()

# ----------------------------------------------------
# 4. 컴파일러 어셋 경로 및 안전 종료 바인딩
# ----------------------------------------------------
if __name__ == "__main__":
    try:
        # 사용자의 실제 대문자 자산 폴더 'assets'을 매핑하여 이미지 엔진 활성화
        ft.app(target=main, assets_dir="assets")
    finally:
        conn.close()
        print("DuckDB 세션 커밋 및 자원 해제가 완료되었습니다.")
        