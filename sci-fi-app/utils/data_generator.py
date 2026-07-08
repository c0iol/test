import numpy as np
import pandas as pd
from dataclasses import dataclass, field, asdict
import random
import time
from datetime import datetime, timedelta

SHIP_SYSTEMS = [
    "曲速引擎", "护盾发生器", "生命维持", "武器系统",
    "传感器阵列", "通讯阵列", "能量核心", "导航计算机",
    "隐形装置", "牵引光束", "量子处理器", "反物质储存"
]

CREW_NAMES = [
    "Alex Chen", "Maria Santos", "James Kim", "Yuki Tanaka",
    "Omar Hassan", "Irina Volkov", "Kwame Osei", "Wei Zhang",
    "Sarah Mitchell", "Raj Patel", "Elena Petrova", "Dmitri Ivanov",
    "Mei Ling", "Carlos Rivera", "Aisha Mohammed", "Liam O'Brien",
    "Sophie Laurent", "Hiro Nakamura", "Anastasia Kuznetsova", "Thabo Mbeki"
]

CREW_ROLES = [
    "舰长", "大副", "首席工程师", "导航员", "科学官",
    "通讯官", "战术官", "医疗官", "轮机长", "安保主管",
    "数据分析师", "量子物理学家", "外星生物学专家", "武器专家", "舵手"
]

SPECIAL_SKILLS = [
    "曲速引擎理论", "外星语言", "战术分析", "生物医学",
    "量子计算", "星际导航", "能量武器", "隐形技术",
    "引力操控", "神经接口", "等离子物理", "人工智能",
    "超空间通讯", "纳米科技", "重力工程"
]

STAR_SYSTEMS = [
    "Proxima Centauri", "Alpha Centauri A", "Alpha Centauri B", "Barnard's Star",
    "Luhman 16", "Wolf 359", "Sirius A", "Sirius B",
    "Epsilon Eridani", "Tau Ceti", "Ross 128", "GJ 1061",
    "Kepler-442", "TRAPPIST-1", "Luyten's Star", "Kapteyn's Star"
]

ANOMALIES = ["暗物质团", "时空裂隙", "量子漩涡", "中子星残骸", "戴森球候选体", "虫洞不稳定区", "引力波源", "不明信号源"]

@dataclass
class ShipTelemetry:
    timestamp: float = field(default_factory=time.time)
    warp_core_temp: float = 0.0
    shield_strength: float = 0.0
    hull_integrity: float = 0.0
    power_output: float = 0.0
    speed_warp_factor: float = 0.0
    life_support_o2: float = 0.0
    energy_reserve: float = 0.0
    radiation_level: float = 0.0
    system_status: dict = field(default_factory=dict)
    alert_level: str = "绿色"

    def to_dict(self):
        return {k: v for k, v in asdict(self).items() if k != "system_status"}


class DataGenerator:
    def __init__(self, seed=None):
        if seed:
            np.random.seed(seed)
        self._ship_telemetry = self._init_telemetry()
        self._anomaly_active = False
        self._anomaly_type = None
        self._last_event_time = time.time()

    def _init_telemetry(self):
        return ShipTelemetry(
            warp_core_temp=85.0 + np.random.randn() * 5,
            shield_strength=92.0 + np.random.randn() * 3,
            hull_integrity=98.5 + np.random.randn() * 1,
            power_output=78.0 + np.random.randn() * 8,
            speed_warp_factor=2.3 + np.random.randn() * 0.5,
            life_support_o2=99.2 + np.random.randn() * 0.3,
            energy_reserve=75.0 + np.random.randn() * 10,
            radiation_level=0.12 + np.random.randn() * 0.03,
            system_status={s: random.choice(["正常", "正常", "正常", "警告", "正常"]) for s in SHIP_SYSTEMS},
            alert_level="绿色"
        )

    def get_telemetry(self):
        t = self._ship_telemetry
        t.timestamp = time.time()
        now = time.time()

        t.warp_core_temp += np.random.randn() * 0.8
        t.warp_core_temp = np.clip(t.warp_core_temp, 60, 150)

        t.shield_strength += np.random.randn() * 0.5
        t.shield_strength = np.clip(t.shield_strength, 0, 100)

        t.hull_integrity += np.random.randn() * 0.1
        t.hull_integrity = np.clip(t.hull_integrity, 0, 100)

        t.power_output += np.random.randn() * 2
        t.power_output = np.clip(t.power_output, 10, 100)

        t.speed_warp_factor += np.random.randn() * 0.2
        t.speed_warp_factor = np.clip(t.speed_warp_factor, 0, 9.9)

        t.life_support_o2 += np.random.randn() * 0.1
        t.life_support_o2 = np.clip(t.life_support_o2, 80, 100)

        t.energy_reserve -= random.uniform(0, 0.5)
        if t.energy_reserve < 20:
            t.energy_reserve += random.uniform(0.5, 2)
        t.energy_reserve = np.clip(t.energy_reserve, 5, 100)

        t.radiation_level += np.random.randn() * 0.01
        t.radiation_level = max(0, t.radiation_level)

        if now - self._last_event_time > random.uniform(8, 20):
            self._trigger_event()
            self._last_event_time = now

        if self._anomaly_active and now - self._last_event_time > 5:
            self._anomaly_active = False
            t.alert_level = random.choice(["绿色", "绿色", "黄色"])

        rand_sys = random.choice(list(t.system_status.keys()))
        if random.random() < 0.05:
            t.system_status[rand_sys] = random.choice(["警告", "严重"])
        else:
            t.system_status[rand_sys] = random.choice(["正常", "正常", "正常", "正常", "警告"])

        statuses = list(t.system_status.values())
        if "严重" in statuses:
            t.alert_level = "红色"
        elif "警告" in statuses:
            t.alert_level = "黄色"
        else:
            t.alert_level = "绿色"

        return t

    def _trigger_event(self):
        self._anomaly_active = True
        event_type = random.choice(["太阳耀斑", "微陨石撞击", "能量波动", "量子扰动", "不明信号", "重力异常"])
        self._anomaly_type = event_type

        if event_type == "太阳耀斑":
            self._ship_telemetry.radiation_level += random.uniform(0.5, 2.0)
            self._ship_telemetry.shield_strength -= random.uniform(5, 15)
        elif event_type == "微陨石撞击":
            self._ship_telemetry.hull_integrity -= random.uniform(0.5, 3)
            self._ship_telemetry.shield_strength -= random.uniform(3, 10)
        elif event_type == "能量波动":
            self._ship_telemetry.power_output += random.uniform(-15, 15)
            self._ship_telemetry.warp_core_temp += random.uniform(5, 15)
        elif event_type == "量子扰动":
            self._ship_telemetry.system_status["量子处理器"] = "警告"
        elif event_type == "不明信号":
            pass
        elif event_type == "重力异常":
            self._ship_telemetry.speed_warp_factor += random.uniform(-1, 1)
            self._ship_telemetry.hull_integrity -= random.uniform(0.2, 1)

        self._ship_telemetry.alert_level = "红色"

    def get_anomaly_info(self):
        if self._anomaly_active:
            return {"active": True, "type": self._anomaly_type}
        return {"active": False, "type": None}

    def get_history(self, minutes=10):
        now = time.time()
        times = [now - i * 0.5 for i in range(minutes * 120)]
        data = {
            "timestamp": times[::-1],
            "warp_core_temp": np.random.randn(len(times)) * 3 + 85,
            "shield_strength": np.random.randn(len(times)) * 4 + 90,
            "hull_integrity": np.random.randn(len(times)) * 0.5 + 98,
            "power_output": np.random.randn(len(times)) * 6 + 75,
            "speed_warp_factor": np.abs(np.random.randn(len(times)) * 0.5 + 2.5),
            "energy_reserve": np.random.randn(len(times)) * 8 + 70,
            "radiation_level": np.abs(np.random.randn(len(times)) * 0.05 + 0.15),
        }
        return pd.DataFrame(data)

    def get_ship_status_df(self):
        telemetry = self.get_telemetry()
        rows = []
        for sys, status in telemetry.system_status.items():
            val = random.uniform(60, 100) if status == "正常" else random.uniform(20, 60)
            rows.append({"系统": sys, "状态": status, "健康度": round(val, 1)})
        return pd.DataFrame(rows)

    def get_crew_data(self):
        n = len(CREW_NAMES)
        crew = []
        for i in range(n):
            skills = random.sample(SPECIAL_SKILLS, k=random.randint(3, 6))
            skill_scores = {s: round(random.uniform(50, 100), 1) for s in skills}
            crew.append({
                "姓名": CREW_NAMES[i],
                "职位": random.choice(CREW_ROLES),
                "年龄": random.randint(25, 55),
                "服役年限": round(random.uniform(1, 25), 1),
                "状态": random.choices(["在岗", "在岗", "在岗", "休息", "轮休", "任务中"], weights=[4, 3, 2, 2, 1, 3])[0],
                "经验等级": random.choice(["初级", "中级", "高级", "精英", "传奇"]),
                "技能评分": skill_scores,
                "任务次数": random.randint(5, 200),
                "忠诚度": round(random.uniform(60, 100), 1),
                "心理评估": random.choice(["稳定", "稳定", "稳定", "良好", "优秀", "需关注"]),
            })
        return crew

    def get_star_map_data(self):
        n_stars = 80
        known = 60
        stars = []
        for i in range(n_stars):
            is_known = i < known
            system = random.choice(STAR_SYSTEMS) if is_known else f"未知天体-{i - known + 1:03d}"
            stars.append({
                "名称": system,
                "x": random.uniform(-500, 500),
                "y": random.uniform(-500, 500),
                "z": random.uniform(-200, 200),
                "类型": random.choice(["恒星", "行星", "白矮星", "中子星", "红巨星", "星云"]) if is_known else "未分类",
                "已知": is_known,
                "宜居度": round(random.uniform(0, 100), 1) if is_known else 0,
                "资源丰富度": round(random.uniform(0, 100), 1) if is_known else round(random.uniform(0, 30), 1),
                "距离_光年": round(random.uniform(1, 1000), 2),
            })
        return pd.DataFrame(stars)

    def get_route_data(self):
        n_points = 50
        t = np.linspace(0, 4 * np.pi, n_points)
        x = 50 * np.sin(t) + np.random.randn(n_points) * 5
        y = 30 * np.cos(t * 1.3) + np.random.randn(n_points) * 5
        z = np.linspace(-20, 80, n_points) + np.random.randn(n_points) * 3

        waypoints = []
        for i in range(n_points):
            waypoints.append({
                "序号": i + 1,
                "x": round(x[i], 2),
                "y": round(y[i], 2),
                "z": round(z[i], 2),
                "类型": "航道点" if i % 5 != 0 else "跃迁节点",
                "危险等级": random.choice(["低", "低", "中", "中", "高"]) if i > 20 else "低",
            })
        return pd.DataFrame(waypoints)

    def get_schedule_data(self, days=7):
        now = datetime.now()
        records = []
        for d in range(days):
            date = now + timedelta(days=d)
            for h in [0, 6, 12, 18]:
                crew_on_shift = random.sample(CREW_NAMES, k=random.randint(4, 8))
                for name in crew_on_shift:
                    records.append({
                        "日期": date.strftime("%Y-%m-%d"),
                        "时段": f"{h:02d}:00-{(h+6)%24:02d}:00",
                        "姓名": name,
                        "岗位": random.choice(CREW_ROLES),
                        "值班区": random.choice(["舰桥", "引擎室", "实验室", "医疗舱", "武器控制", "导航室"]),
                    })
        return pd.DataFrame(records)

    def get_mission_log(self, count=30):
        missions = []
        for i in range(count):
            days_ago = random.randint(0, 365)
            date = datetime.now() - timedelta(days=days_ago)
            missions.append({
                "任务编号": f"M-{2024 + random.randint(0, 2)}-{random.randint(1000, 9999)}",
                "日期": date.strftime("%Y-%m-%d"),
                "类型": random.choice(["勘探", "外交", "防御", "科研", "救援", "贸易", "侦查"]),
                "目的地": random.choice(STAR_SYSTEMS),
                "状态": random.choice(["成功", "成功", "成功", "部分成功", "失败"]),
                "指挥官": random.choice(CREW_NAMES),
                "备注": random.choice([
                    "发现新型生命体", "遭遇海盗", "收集稀有矿物",
                    "建立外交关系", "修复空间站", "无异常",
                    "遭遇时空异常", "成功谈判"
                ]),
            })
        return pd.DataFrame(missions)
