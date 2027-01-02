import random

MAX_NUMBER = 100 #1~100 사이 숫자

INNINGS = 9     #9이닝 게임
HOMERUN = 2     #홈런(5%)
TRIPLE = 4      #3루타(4%)
DOUBLE = 10     #2루타(12%)
SINGLE = 25     #1루타(30%)
                #삼진(49%)

RESULT_NAMES = {4:"홈런", 3:"3루타", 2:"2루타", 1:"1루타", 0:"삼진"}


# 1. 두 숫자의 거리 구하기
def get_distance(a: int, b: int) -> int:
    one_way = abs(a-b)
    other_way = MAX_NUMBER - one_way
    return min(one_way, other_way)


# 2. 숫자 간 거리에 따른 타석 결과
def get_bases(distance: int) -> int:
    if distance <= HOMERUN: #홈런
        return 4
    if distance <= TRIPLE: #3루타
        return 3
    if distance <= DOUBLE: #2루타
        return 2
    if distance <= SINGLE: #1루타
        return 1
    return 0 #삼진


# 3. 타석 결과에 따른 주자 전진 및 득점시키기
def move_runners(runners: list[int], bases: int) -> tuple[list[int], int]:
    remaining = []
    score = 0
    for position in runners + [0]:
        new_position = position + bases
        if new_position >= 4:
            score += 1
        else:
            remaining.append(new_position)
    return remaining, score


# 4. 1~100 사이의 숫자 입력하기
def ask_number(message:str) -> int:
    while True:
        text = input(message)
        try:
            number = int(text)
        except ValueError:
            print("  숫자를 입력해 주세요.")
            continue
        if number < 1 or number > MAX_NUMBER:
            print(f"  1부터 {MAX_NUMBER} 사이로 입력해 주세요.")
            continue
        return number


# 5. 삼진이 나올 때까지 공격 or 수비를 반복하며 점수 계산하기
def play_attack(is_my_attack: bool) -> int:
    runners = []
    total = 0
    while True:
        if is_my_attack:
            my_number = ask_number(" 타격할 숫자(1~100): ")
        else:
            my_number = ask_number(" 투구할 숫자(1~100): ")
        computer_number = random.randint(1, MAX_NUMBER)

        distance = get_distance(my_number, computer_number)
        bases = get_bases(distance)
        print(f" 나 {my_number} / 컴퓨터 {computer_number}"
              f" /거리 {distance} -> {RESULT_NAMES[bases]}")

        if bases == 0:
            return total

        runners, score = move_runners(runners, bases)
        total += score
        if score > 0:
            print(f" {score}점 득점!")
        if runners:
            print(f" 주자: {sorted(runners)}루")


# 6. 게임 시작 전에 규칙과 확률 보여주기
def show_rules() -> None:
    # 숫자가 원형이라, 거리 n 이하에 드는 숫자는 양쪽 n개씩 + 자기 자신 1개
    homerun = HOMERUN * 2 + 1
    triple = (TRIPLE - HOMERUN) * 2
    double = (DOUBLE - TRIPLE) * 2
    single = (SINGLE - DOUBLE) * 2
    strikeout = MAX_NUMBER - homerun - triple - double - single

    print("================ 숫자 야구 ================")
    print("[규칙]")
    print(f"- 1~{MAX_NUMBER} 숫자가 원처럼 이어져요. {MAX_NUMBER} 다음은 1!")
    print("- 공격: 컴퓨터가 숨긴 숫자를 맞혀 보세요.")
    print("- 수비: 내가 숨긴 숫자를 컴퓨터가 맞혀요.")
    print("- 두 숫자가 가까울수록 좋은 타구가 나와요.")
    print("- 삼진이 나오면 그 공격은 끝나요.")
    print(f"- {INNINGS}회까지 점수가 높은 쪽이 이겨요.")
    print()
    print("[거리와 확률]")
    print(f"- 홈런  : 거리 0~{HOMERUN} ({homerun}%)")
    print(f"- 3루타 : 거리 {HOMERUN + 1}~{TRIPLE} ({triple}%)")
    print(f"- 2루타 : 거리 {TRIPLE + 1}~{DOUBLE} ({double}%)")
    print(f"- 1루타 : 거리 {DOUBLE + 1}~{SINGLE} ({single}%)")
    print(f"- 삼진  : 거리 {SINGLE + 1} 이상 ({strikeout}%)")
    print()
    print("그만하려면 Control + C")
    print("===========================================")
    input("엔터를 누르면 시작합니다! ")


# 7. 메인 함수
def main() -> None:
    my_score = 0
    computer_score = 0

    show_rules()

    for inning in range(1, INNINGS + 1):
        print(f"\n[{inning}회] 내 공격")
        my_score += play_attack(True)

        print(f"\n[{inning}회] 내 수비")
        computer_score += play_attack(False)

        print(f"\n--- {inning}회 끝: 나 {my_score} : {computer_score} 컴퓨터 ---")

    if my_score > computer_score:
        print("\n이겼습니다!")
    elif my_score < computer_score:
        print("\n졌습니다.")
    else:
        print("\n무승부입니다.")


# 메인 함수 호출
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n게임을 종료합니다.")