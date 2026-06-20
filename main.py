import flet as ft
import duckdb
import os

# ----------------------------------------------------
# 1. DuckDB 경로 지정 (DBeaver 연동 경로와 완벽 일치)
# ----------------------------------------------------
db_path = r'C:\db\db_homework\naruto.db'

# 폴더가 없을 경우 생성하는 안전장치
db_dir = os.path.dirname(db_path)
if not os.path.exists(db_dir):
    os.makedirs(db_dir)

conn = duckdb.connect(database=db_path)

# ----------------------------------------------------
# 2. [관계형 스키마 정의] 테이블 초기화 및 가상 시나리오 데이터 삽입
# ----------------------------------------------------

# 옛날 데이터나 IF NOT EXISTS 제약으로 인해 데이터가 안 들어가는 현상을 방지하기 위해 드롭 후 재생성
conn.execute("DROP TABLE IF EXISTS skill;")
conn.execute("DROP TABLE IF EXISTS property;")
conn.execute("DROP TABLE IF EXISTS allies;")
conn.execute("DROP TABLE IF EXISTS village;")

# (1) village 마스터 테이블 생성
conn.execute("""
    CREATE TABLE village (
        Ninja_id INTEGER PRIMARY KEY,
        Ninja_name VARCHAR,
        Ninja_rank VARCHAR,
        physical INTEGER,
        Ninja_img VARCHAR
    );
""")

conn.execute("INSERT INTO village VALUES (1001, '센주 츠나데', '호카게', 163, 'tsunadejpg.jpg');")
conn.execute("INSERT INTO village VALUES (1002, '지라이야', '전설의 3닌자', 191, 'jiraiya.jpg');")
conn.execute("INSERT INTO village VALUES (2001, '하타케 카카시', '상급닌자', 181, 'kakashi.jpg');")
conn.execute("INSERT INTO village VALUES (2002, '마이트 가이', '상급닌자', 184, 'gai.jpg');")
conn.execute("INSERT INTO village VALUES (2003, '사루토비 아스마', '상급닌자', 191, 'asma.jpg');")
conn.execute("INSERT INTO village VALUES (2004, '유히 쿠레나이', '상급닌자', 169, 'kurenai.jpg');")
conn.execute("INSERT INTO village VALUES (2005, '야마토', '상급닌자', 178, 'yamato.jpg');")
conn.execute("INSERT INTO village VALUES (2006, '우치하 이타치', '탈주닌자', 178, 'itachi.jpg');")
conn.execute("INSERT INTO village VALUES (2007, '모리노 이비키', '특별상급닌자', 193, 'ibiki.jpg');")
conn.execute("INSERT INTO village VALUES (2008, '야만나카 이노이치', '상급닌자', 180, 'inoichi.jpg');")
conn.execute("INSERT INTO village VALUES (2009, '나라 시카쿠', '상급닌자', 175, 'shikagujpg.jpg');")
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

# 🌟 모래마을 3남매 인적 데이터 (나뭇잎 부수기 시점 반영)
conn.execute("INSERT INTO village VALUES (4010, '가아라', '하급닌자', 166, 'gaara.jpg');")
conn.execute("INSERT INTO village VALUES (4011, '테마리', '하급닌자', 165, 'temari.jpg');")
conn.execute("INSERT INTO village VALUES (4012, '칸쿠로', '하급닌자', 175, 'kankuro.jpg');")

# (2) property 테이블 생성 및 초기화
conn.execute("""
    CREATE TABLE property (
        Property_id INTEGER PRIMARY KEY,
        Ninja_id INTEGER,
        Property VARCHAR
    );
""")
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
conn.execute("INSERT INTO property VALUES (522, 2010, '배가 (양둔)');")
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

# 🌟 모래마을 3남매 속성 추가
conn.execute("INSERT INTO property VALUES (538, 4010, '모래 (자둔/토둔)');")
conn.execute("INSERT INTO property VALUES (539, 4011, '바람 (풍둔)');")
conn.execute("INSERT INTO property VALUES (540, 4012, '꼭두각시 (비술)');")

# (3) skill 테이블 생성 및 초기화
conn.execute("""
    CREATE TABLE skill (
        ninja_skill VARCHAR,
        Ninja_id INTEGER,
        Property_id INTEGER,
        dangerous VARCHAR
    );
""")
conn.execute("INSERT INTO skill VALUES ('괴력 펀치', 1001, NULL, '상');")
conn.execute("INSERT INTO skill VALUES ('창조재생', 1001, NULL, '최상');")
conn.execute("INSERT INTO skill VALUES ('화둔 두꺼비 유염탄', 1002, 503, '상');")
conn.execute("INSERT INTO skill VALUES ('토둔 황천늪', 1002, NULL, '중');")
conn.execute("INSERT INTO skill VALUES ('선법 대옥나선환', 1002, NULL, '최상');")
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
conn.execute("INSERT INTO skill VALUES ('부분 배가의 술', 2010, 522, '중');")
conn.execute("INSERT INTO skill VALUES ('초 배가의 술', 2010, 522, '상');")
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

# 🌟 모래마을 3남매 술법 추가 (인형술사 칸쿠로 명시)
conn.execute("INSERT INTO skill VALUES ('사박궤 (모래지옥)', 4010, 538, '최상');")
conn.execute("INSERT INTO skill VALUES ('족참암 (거대 부채 풍압)', 4011, 539, '상');")
conn.execute("INSERT INTO skill VALUES ('꼭두각시 술법 (인형 카라스 조종)', 4012, 540, '상');")

# (4) allies 테이블 생성 및 초기화
conn.execute("""
    CREATE TABLE allies (
        Allies_id INTEGER PRIMARY KEY,
        Ninja_id INTEGER,
        From_village VARCHAR,
        support_reason VARCHAR
    );
""")
conn.execute("INSERT INTO allies VALUES (701, 4001, '나뭇잎마을', '구미 제어 및 아카츠키 공동 전선 구축 지원');")
conn.execute("INSERT INTO allies VALUES (702, 1001, '바위마을', '닌자 연합군 의술 및 방어 병력 긴급 파견');")
conn.execute("INSERT INTO allies VALUES (703, 2001, '안개마을', '국경 수비대 합동 전술 및 정보 장교 공유');")
conn.execute("INSERT INTO allies VALUES (704, 3001, '구름마을', '부수기 방어 작전 참모 및 특수 통신 부대 협력');")

# 🌟 [가상 시나리오 설정 완벽 매핑] 오로치마루의 이간질을 간파하고 나뭇잎을 돕기 위해 긴급 참전한 설정
conn.execute("INSERT INTO allies VALUES (705, 4010, '모래마을', '[IF 시나리오] 오로치마루의 이간질 음모를 간파하고, 나뭇잎 마을 부수기를 저지하기 위해 긴급 파견된 최고 전력');")
conn.execute("INSERT INTO allies VALUES (706, 4011, '모래마을', '[IF 시나리오] 오로치마루의 이간질 음모를 간파하고, 나뭇잎 마을 부수기를 저지하기 위해 긴급 파견된 최고 전력');")
conn.execute("INSERT INTO allies VALUES (707, 4012, '모래마을', '[IF 시나리오] 오로치마루의 이간질 음모를 간파하고, 나뭇잎 마을 부수기를 저지하기 위해 긴급 파견된 최고 전력');")


# ----------------------------------------------------
# 3. Flet 애플리케이션 메인 UI 레이아웃 정의
# ----------------------------------------------------
def main(page: ft.Page):
    page.title = "나뭇잎마을 부수기 "
    page.theme_mode = ft.ThemeMode.DARK
    page.window_width = 1250  
    page.window_height = 850
    page.padding = 20
    
    page.update() 

    # --- [상단 멀티 조건 검색 컴포넌트] ---
    name_input = ft.TextField(label="닌자 이름 또는 ID", hint_text="예: 카카시, 가아라", expand=1)
    property_input = ft.TextField(label="보유 속성", hint_text="예: 수둔, 모래", expand=1)
    skill_input = ft.TextField(label="사용 기술 / 위험도", hint_text="예: 사박궤, 최상", expand=1)
    allies_input = ft.TextField(label="동맹국 / 지원사유", hint_text="예: 모래마을", expand=1)

    # --- [좌측 데이터 행정 관리 조작 컴포넌트 (CRUD 기능성 보장)] ---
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
    # [R] Read: 데이터 4개 테이블 복합 JOIN 조건부 조회 및 카드 출력
    # ----------------------------------------------------
    # ----------------------------------------------------
    # [R] Read: 데이터 4개 테이블 복합 JOIN 조건부 조회 및 카드 출력 (바인딩 버그 완벽 수정)
    # ----------------------------------------------------
    def render_ninja_cards():
        ninja_list_area.controls.clear()
        
        q_name = name_input.value.strip()
        q_prop = property_input.value.strip()
        q_skill = skill_input.value.strip()
        q_allies = allies_input.value.strip() 
        
        sql = """
            SELECT DISTINCT 
                v.Ninja_id, v.Ninja_name, v.Ninja_rank, v.physical, v.Ninja_img,
                a.From_village, a.support_reason
            FROM village v
            LEFT JOIN property p ON v.Ninja_id = p.Ninja_id
            LEFT JOIN skill s ON v.Ninja_id = s.Ninja_id
            LEFT JOIN allies a ON v.Ninja_id = a.Ninja_id
            WHERE 1=1
        """
        params = []
        
        # [A] 🌟 이름/계급 다중 파라미터 매핑 버그 교정 완료 영역
        if q_name:
            if q_name.isdigit():
                sql += " AND v.Ninja_id = ?"
                params.append(int(q_name))
            else:
                # 쿼리문에 물음표(?)가 2개 존재하므로 정확히 2개의 검색 패턴 인자를 순서대로 주입합니다.
                sql += " AND (v.Ninja_name LIKE ? OR v.Ninja_rank LIKE ?)"
                params.append(f"%{q_name}%") # 1번째 ? (Ninja_name)에 바인딩
                params.append(f"%{q_name}%") # 2번째 ? (Ninja_rank)에 바인딩
                
        if q_prop:
            sql += " AND p.Property LIKE ?"
            params.append(f"%{q_prop}%")
            
        if q_skill:
            sql += " AND (s.ninja_skill LIKE ? OR s.dangerous LIKE ?)"
            params.append(f"%{q_skill}%") # 1번째 ? (ninja_skill)에 바인딩
            params.append(f"%{q_skill}%") # 2번째 ? (dangerous)에 바인딩
            
        if q_allies:
            sql += " AND (a.From_village LIKE ? OR a.support_reason LIKE ?)"
            params.append(f"%{q_allies}%") # 1번째 ? (From_village)에 바인딩
            params.append(f"%{q_allies}%") # 2번째 ? (support_reason)에 바인딩
            
        sql += " ORDER BY v.Ninja_id ASC"
        
        # 수정된 파라미터셋을 들고 DuckDB 질의 컴파일 수행
        ninja_results = conn.execute(sql, params).fetchall()
        
        if not ninja_results:
            status_text.value = "⚠️ 조건에 부합하는 전투 전력 및 지원군 정보가 명부에 없습니다."
            status_text.color = "amber400"
            page.update()
            return

        for ninja in ninja_results:
            n_id, n_name, n_rank, n_physical, n_img, a_village, a_reason = ninja
            
            p_rows = conn.execute("SELECT Property FROM property WHERE Ninja_id = ?", [n_id]).fetchall()
            p_str = ", ".join([row[0] for row in p_rows]) if p_rows else "보유 속성 없음"
            
            s_rows = conn.execute("SELECT ninja_skill, dangerous FROM skill WHERE Ninja_id = ?", [n_id]).fetchall()
            s_str = ", ".join([f"{row[0]}(위험도:{row[1]})" for row in s_rows]) if s_rows else "등록된 기술 없음"
            
            allies_str = f"[{a_village}] {a_reason}" if a_village else "확인된 파견 지원군 없음 (단독 방어 공조)"
            img_path = f"/{n_img}" if n_img else "/naruto.jpg"

            ninja_card = ft.Card(
                content=ft.Container(
                    padding=15,
                    content=ft.Row([
                        ft.Container(
                            content=ft.Image(
                                src=img_path,
                                width=90,
                                height=125, 
                                fit=ft.BoxFit.COVER,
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
                            ft.Text(f"🤝 동맹국 전력: {allies_str}", color="cyan200", size=13, weight=ft.FontWeight.W_500),
                        ], expand=True)
                    ], alignment=ft.MainAxisAlignment.START, vertical_alignment=ft.CrossAxisAlignment.CENTER)
                )
            )
            ninja_list_area.controls.append(ninja_card)
            
        page.update()
    

    # ----------------------------------------------------
    # [C/U/D] 데이터 행정 제어 기능 레이어 (Insert, Update, Delete)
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
# ----------------------------------------------------
    # [U] Update: 전투 전력 정보 갱신 (DuckDB 2개 파라미터 바인딩 버그 완벽 수정)
    # ----------------------------------------------------
    def update_ninja(e):
        """
        입력된 고유 ID 존재 여부를 판별하고, 입력값이 존재하는 
        세부 항목만 선별적으로 DB 레코드를 동적 갱신하는 트랜잭션 함수
        """
        # [A] 필수 식별자 유효성 선행 검사
        if not crud_id.value:
            status_text.value = "❌ 오류: 수정을 진행할 대상의 고유 ID가 비어있습니다."
            status_text.color = "red400"
            page.update()
            return
            
        try:
            target_id = int(crud_id.value)
        except ValueError:
            status_text.value = "❌ 오류: 고유 ID는 반드시 숫자 형태여야 합니다."
            status_text.color = "red400"
            page.update()
            return
            
        # [B] 데이터베이스 커널 스캔 후 매칭 검증
        exists = conn.execute("SELECT COUNT(*) FROM village WHERE Ninja_id = ?", [target_id]).fetchone()[0]
        if not exists:
            status_text.value = f"❌ 오류: 호적 명부에 존재하지 않는 ID({target_id})입니다."
            status_text.color = "red400"
            page.update()
            return

        # [C] 🌟 바인딩 에러 교정 완료 영역
        # ? 위치 지정자가 2개이므로, 매핑 파라미터 리스트도 [수정할 값, target_id] 형태로 2개를 완벽히 페어링하여 전송합니다.
        updated_fields = []
        if crud_name.value:
            conn.execute("UPDATE village SET Ninja_name = ? WHERE Ninja_id = ?", [crud_name.value, target_id])
            updated_fields.append("이름")
        if crud_rank.value:
            conn.execute("UPDATE village SET Ninja_rank = ? WHERE Ninja_id = ?", [crud_rank.value, target_id])
            updated_fields.append("계급")
        if crud_physical.value:
            try:
                conn.execute("UPDATE village SET physical = ? WHERE Ninja_id = ?", [int(crud_physical.value), target_id])
                updated_fields.append("신체정보")
            except ValueError:
                status_text.value = "⚠️ 경고: 신체 정보 치수가 숫자가 아니어서 계급/이름 등만 수정되었습니다."
        if crud_img.value:
            conn.execute("UPDATE village SET Ninja_img = ? WHERE Ninja_id = ?", [crud_img.value.strip(), target_id])
            updated_fields.append("이미지")

        if not updated_fields:
            status_text.value = "⚠️ 알림: 수정할 값을 입력창(이름, 계급, 키 등)에 기입 후 수정 버튼을 눌러주세요."
            status_text.color = "amber400"
            page.update()
            return

        # [D] 상태 피드백 시각화 및 프론트엔드 동기화
        status_text.value = f"🔄 갱신 완료: ID {target_id}번의 항목({', '.join(updated_fields)})이 성공적으로 업데이트되었습니다."
        status_text.color = "amber400"
        
        clear_crud_inputs()  # 입력 버퍼 초기화
        render_ninja_cards() # 전체 리스트 리렌더링

    # ----------------------------------------------------
    # [D] Delete: 명부 군사 전력 제명 함수
    # ----------------------------------------------------
    def delete_ninja(e):
        if not crud_id.value:
            status_text.value = "❌ 오류: 제명 처리할 대상의 고유 ID가 누락되었습니다."
            status_text.color = "red400"
            page.update()
            return
        try:
            target_id = int(crud_id.value)
            exists = conn.execute("SELECT COUNT(*) FROM village WHERE Ninja_id = ?", [target_id]).fetchone()[0]
            if not exists:
                status_text.value = "❌ 오류: 명부에 없는 식별 번호입니다."
                status_text.color = "red400"
                page.update()
                return
                
            conn.execute("DELETE FROM village WHERE Ninja_id = ?;", [target_id])
            status_text.value = f"🗑️ 제명 완료: 식별코드 {target_id}번 데이터가 소멸되었습니다."
            status_text.color = "red400"
            
            clear_crud_inputs()
            render_ninja_cards()
        except Exception as ex:
            status_text.value = f"❌ 제명 연산 실패: {ex}"
            status_text.color = "red400"
            page.update()

    # ----------------------------------------------------
    # [기타 필수 유틸리티] 유저 인터페이스 상태 제어 및 검색 트리거 함수들
    # ----------------------------------------------------
    def search_click(e):
        """상단 멀티 조건 검색 버튼을 누르면 DB 조회를 트리거하는 가교 함수"""
        status_text.value = "🔍 조건 검색 질의가 DuckDB 코어 엔진에 전달되었습니다."
        status_text.color = "blue200"
        render_ninja_cards()

    def reset_click(e):
        """검색 창 버퍼를 모두 비우고 초기 화면 상태로 되돌리는 함수"""
        name_input.value = ""
        property_input.value = ""
        skill_input.value = ""
        allies_input.value = ""
        status_text.value = "🔄 전체 전투 명부 동기화가 완료되었습니다."
        status_text.color = "cyan400"
        render_ninja_cards()

    def clear_crud_inputs():
        """CRUD 조작 성공 후 좌측 패널 텍스트 필드를 비워주는 초기화 함수"""
        crud_id.value = ""
        crud_name.value = ""
        crud_rank.value = None
        crud_physical.value = ""
        crud_img.value = "naruto.jpg"
        page.update()
    # ====================================================================
# 파일명: main.py (Use Case: 전투 전력 정보 갱신 트랜잭션 오류 교정본)
# ====================================================================



    # ----------------------------------------------------
    # 4. 레이아웃 컴포넌트 공간 전개 및 뷰 계층 구조 바인딩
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
        ft.Row([name_input, property_input, skill_input, allies_input], spacing=10),
        ft.Row([
            ft.ElevatedButton("🔍 조건 검색", icon="search", on_click=search_click, height=45, bgcolor="blue700", color="white"),
            ft.OutlinedButton("🔄 초기화 (전체보기)", on_click=reset_click, height=45),
        ], alignment=ft.MainAxisAlignment.END, spacing=10),
        ft.Divider(height=10),
        status_text,
        ft.Text("📜 나뭇잎마을 데이터베이스 조회 현황 (Read - 4개 테이블 LEFT JOIN 체계)", size=14, color="grey400"),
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
# 5. 엔트리 포인트 및 안전 세션 소멸자 정의
# ----------------------------------------------------
if __name__ == "__main__":
    try:
        ft.app(target=main, assets_dir="assets")
    finally:
        conn.close()
        print("DuckDB 세션 커밋 및 자원 해제가 완료되었습니다.")
