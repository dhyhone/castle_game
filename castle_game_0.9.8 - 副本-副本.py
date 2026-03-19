import pygame
import math
import random
from collections import defaultdict, deque

# -------------------------- 常量定义 --------------------------
BASE_WIDTH = 1920
BASE_HEIGHT = 1080
FPS = 30

# 颜色定义
ALL_COLORS = [
    (0, 100, 255), (255, 0, 100), (255, 150, 0), (0, 200, 50),
    (150, 0, 200), (0, 200, 200), (255, 220, 0), (220, 50, 50),
    (100, 180, 255), (100, 255, 150), (180, 100, 50), (255, 50, 200)
]
COLOR_NAMES = ["蓝", "粉", "橙", "绿", "紫", "青", "黄", "红", "浅蓝", "浅绿", "棕", "洋红"]
COLOR_TRANSPARENT_BG = (220, 220, 220)
COLOR_TRANSPARENT_BORDER = (150, 150, 150)
COLOR_NEUTRAL = (100, 100, 100)
COLOR_ROAD = (200, 200, 200)
COLOR_ROAD_HIGHLIGHT = (150, 150, 255)
COLOR_ARROW = (50, 50, 50)
COLOR_WIN_TEXT = (255, 255, 255)
COLOR_BACKGROUND = (240, 240, 240)
COLOR_SELECT_TEXT = (50, 50, 50)
COLOR_BUTTON_BG = (180, 210, 255)
COLOR_BUTTON_BORDER = (0, 0, 0)
COLOR_BUTTON_HOVER = (150, 180, 225)
COLOR_BUTTON_ACTIVE = (120, 150, 195)
COLOR_DIFFICULTY_BUTTON = (200, 220, 255)
COLOR_DIFFICULTY_HOVER = (170, 190, 225)
COLOR_DISABLED = (180, 180, 180)
COLOR_TEAM_CIRCLE_BG = (255, 255, 255)
COLOR_TEAM_CIRCLE_BORDER = (0, 0, 0)

# 游戏数值常量
CASTLE_MIN_SIZE = 4
CASTLE_MAX_SIZE = 80
CASTLE_MAX_SIZE_LARGE = 120              # 大城堡最大尺寸
MAX_ARMY = 20
MAX_ARMY_LARGE = 30                     # 大城堡最大兵力
ARMY_GROW_SPEED = 1
ARMY_GROW_INTERVAL = 1000
ARMY_GROW_INTERVAL_LARGE = 750          # 大城堡生成间隔
INITIAL_NEUTRAL_ARMY = 8
SOLDIER_BASE_SIZE = 4
SOLDIER_SIZE_PER_ARMY = 4
SOLDIER_SPEED = 3
ARROW_OFFSET = 106
SEND_COOLDOWN = 300  # 新增：发兵冷却时间（毫秒），防止一次按键触发多次

# 游戏状态常量
GAME_STATE_MODE_SELECT = "mode_select"
GAME_STATE_GAME_MODE_SELECT = "game_mode_select"   # 新增：经典/扩展模式选择
GAME_STATE_BATTLE_SETUP = "battle_setup"
GAME_STATE_MAP_SETUP = "map_setup"
GAME_STATE_PLAY = "play"
GAME_STATE_SETTINGS = "settings"
GAME_STATE_RESOLUTION_SETTINGS = "resolution_settings"
GAME_STATE_KEY_SETTINGS = "key_settings"
GAME_STATE_PAUSED = "paused"
GAME_STATE_COLOR_SETTINGS = "color_settings"  # 新增：颜色设置界面状态
# 游戏状态常量（在现有常量后面添加）
GAME_STATE_MAP_EDITOR = "map_editor"       # 新增：自定义地图编辑器
GAME_STATE_EDITOR_MENU = "editor_menu"     # 新增：编辑器内的弹出菜单
GAME_STATE_SOUND_SETTINGS = "sound_settings"  # 新增：音效设置界面

# 地图配置（在现有配置后面添加）
CUSTOM_MAP_DATA_VERSION = "1.0"
# -------------------------- 音效常量定义 --------------------------
DEFAULT_SFX_VOLUME = 0.3  # 默认音效音量 (0.0 - 1.0)

# 分辨率配置
RESOLUTIONS = [(800, 600), (1280, 720), (1920, 1080), (2560, 1440)]

# 难度配置
DIFFICULTIES = ["简单", "中等", "困难"]
ROLE_OPTIONS = ["玩家", "简单", "中等", "困难"]
DIFFICULTY_COLORS = {
    "简单": (100, 200, 100),
    "中等": (255, 200, 50),
    "困难": (255, 100, 100)
}
DIFFICULTY_INTERVALS = {
    "简单": 3000,
    "中等": 1000,
    "困难": 1000
}
# 简单AI动态间隔：城堡数>4时的间隔
SIMPLE_AI_INTERVAL_AFTER_4_CASTLES = 1500
BACK_CASTLE_CHECK_INTERVAL = 1500
# 中等AI动作间隔调整：执行前间隔+执行间隔=最少1秒
MEDIUM_AI_PRE_ACTION_INTERVAL = 800  # 执行前间隔
MEDIUM_AI_ACTION_INTERVAL = 1000     # 执行动作间隔
HARD_AI_ACTION_INTERVAL = 500
DIFFICULTY_SEND_RATIO = {
    "简单": 0.5,
    "中等": 0.5,
    "困难": 0.5
}
CASTLE_PRIORITY = {
    "前线": 3,
    "扩张": 2,
    "后方": 1
}

# 地图配置
MAP_MARGIN = 180
SAFE_SCALE_FACTOR = 0.92
MAP_CASTLE_ABSOLUTE_MIN = 5
MAP_CASTLE_ABSOLUTE_MAX = 25
DEFAULT_CASTLE_MIN = 15
DEFAULT_CASTLE_MAX = 17
CASTLE_MIN_CONNECTIONS = 2
CASTLE_MAX_CONNECTIONS = 4

# 操作方案常量
OP_TYPE_MOUSE = "鼠标"
OP_TYPE_KEY1 = "键盘1"
OP_TYPE_KEY2 = "键盘2"
OP_TYPE_KEY3 = "键盘3"
OP_TYPE_AI = "AI控制"

# 操作方案按键映射
OP_KEY_MAPPING = {
    OP_TYPE_KEY1: {
        "up": pygame.K_w,
        "left": pygame.K_a,
        "down": pygame.K_s,
        "right": pygame.K_d,
        "send": pygame.K_SPACE,
        "switch_dir1": pygame.K_q,
        "switch_dir2": pygame.K_e
    },
    OP_TYPE_KEY2: {
        "up": pygame.K_KP8,
        "left": pygame.K_KP4,
        "down": pygame.K_KP5,
        "right": pygame.K_KP6,
        "send": pygame.K_KP_PLUS,
        "switch_dir1": pygame.K_KP7,
        "switch_dir2": pygame.K_KP9
    },
    OP_TYPE_KEY3: {
        "up": pygame.K_i,
        "left": pygame.K_j,
        "down": pygame.K_k,
        "right": pygame.K_l,
        "send": pygame.K_o,
        "switch_dir1": pygame.K_u,
        "switch_dir2": pygame.K_p
    }
}

# 手柄配置
JOYSTICK_DEADZONE = 0.2
JOYSTICK_AXIS_X = 0
JOYSTICK_AXIS_Y = 1
JOYSTICK_BUTTON_SEND = 0  # Xbox手柄A键
JOYSTICK_INPUT_COOLDOWN = 20  # 手柄输入冷却，防止连续触发

# 鼠标点击防误触
MOUSE_CLICK_DELAY = 250

# 虚拟光标常量
VIRTUAL_CURSOR_SIZE = 16               # 基础分辨率下光标大小
VIRTUAL_CURSOR_COLOR = (255, 100, 100) # 光标主体色（红色，醒目）
VIRTUAL_CURSOR_BORDER_COLOR = (0, 0, 0)# 光标边框色（黑色）
VIRTUAL_CURSOR_SPEED = 14               # 光标移动速度（基础分辨率）
VIRTUAL_CURSOR_INPUT_COOLDOWN = 10     # 光标移动冷却（ms，防止连点）

JOYSTICK_CURSOR_MAX_SPEED = 15 # 手柄光标最大移动速度（推满摇杆时）
JOYSTICK_CURSOR_MIN_SPEED = 5 # 手柄光标最小移动速度（轻推摇杆时）
JOYSTICK_INPUT_COOLDOWN = 1 # 手柄摇杆防抖冷却（仅防硬件抖动）

# -------------------------- 工具函数和类 --------------------------
def get_hexagon_points(center_x, center_y, size):
    points = []
    for i in range(6):
        angle = math.pi / 3 * i - math.pi / 6
        x = center_x + size * math.cos(angle)
        y = center_y + size * math.sin(angle)
        points.append((x, y))
    return points
def get_octagon_points(center_x, center_y, size):
    points = []
    for i in range(8):
        angle = math.pi / 4 * i - math.pi / 8   # 八边形第一个顶点偏转22.5度使其平整
        x = center_x + size * math.cos(angle)
        y = center_y + size * math.sin(angle)
        points.append((x, y))
    return points

class UnionFind:
    def __init__(self, size):
        self.parent = list(range(size))
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, x, y):
        fx = self.find(x)
        fy = self.find(y)
        if fx != fy:
            self.parent[fy] = fx
            return True
        return False
    def is_connected(self, x, y):
        return self.find(x) == self.find(y)

def poisson_disk_sampling(width, height, min_dist, max_points, max_retries=30):
    cell_size = min_dist / math.sqrt(2)
    grid_width = math.ceil(width / cell_size)
    grid_height = math.ceil(height / cell_size)
    grid = [[None for _ in range(grid_height)] for _ in range(grid_width)]
    points = []
    process_list = []

    first_x = random.uniform(0, width)
    first_y = random.uniform(0, height)
    first_point = (first_x, first_y)
    process_list.append(first_point)
    points.append(first_point)
    grid_x = int(first_x / cell_size)
    grid_y = int(first_y / cell_size)
    grid[grid_x][grid_y] = first_point

    while process_list and len(points) < max_points:
        sample_idx = random.randint(0, len(process_list) - 1)
        sample_point = process_list[sample_idx]
        found = False

        for _ in range(max_retries):
            angle = random.uniform(0, math.pi * 2)
            radius = random.uniform(min_dist, min_dist * 2)
            new_x = sample_point[0] + radius * math.cos(angle)
            new_y = sample_point[1] + radius * math.sin(angle)

            if 0 <= new_x < width and 0 <= new_y < height:
                grid_x = int(new_x / cell_size)
                grid_y = int(new_y / cell_size)
                valid = True

                for dx in range(-2, 3):
                    for dy in range(-2, 3):
                        if 0 <= grid_x + dx < grid_width and 0 <= grid_y + dy < grid_height:
                            neighbor = grid[grid_x + dx][grid_y + dy]
                            if neighbor:
                                dist = math.hypot(new_x - neighbor[0], new_y - neighbor[1])
                                if dist < min_dist:
                                    valid = False
                                    break
                    if not valid:
                        break

                if valid:
                    new_point = (new_x, new_y)
                    points.append(new_point)
                    process_list.append(new_point)
                    grid[grid_x][grid_y] = new_point
                    found = True
                    break

        if not found:
            process_list.pop(sample_idx)

    return points

class Triangle:
    def __init__(self, p1, p2, p3):
        self.points = [p1, p2, p3]
        self.edges = [(p1, p2), (p2, p3), (p3, p1)]
        self.circum_center, self.circum_radius = self._calculate_circumcircle()
    def _calculate_circumcircle(self):
        p1, p2, p3 = self.points
        d = 2 * (p1[0] * (p2[1] - p3[1]) + p2[0] * (p3[1] - p1[1]) + p3[0] * (p1[1] - p2[1]))
        if d == 0:
            return (0, 0), float('inf')
        ux = ((p1[0]**2 + p1[1]**2) * (p2[1] - p3[1]) + (p2[0]**2 + p2[1]**2) * (p3[1] - p1[1]) + (p3[0]**2 + p3[1]**2) * (p1[1] - p2[1])) / d
        uy = ((p1[0]**2 + p1[1]**2) * (p3[0] - p2[0]) + (p2[0]**2 + p2[1]**2) * (p1[0] - p3[0]) + (p3[0]**2 + p3[1]**2) * (p2[0] - p1[0])) / d
        radius = math.hypot(ux - p1[0], uy - p1[1])
        return (ux, uy), radius
    def is_point_in_circumcircle(self, point):
        dist = math.hypot(point[0] - self.circum_center[0], point[1] - self.circum_center[1])
        return dist <= self.circum_radius

def bowyer_watson(points):
    if len(points) < 3:
        return []
    
    min_x = min(p[0] for p in points)
    min_y = min(p[1] for p in points)
    max_x = max(p[0] for p in points)
    max_y = max(p[1] for p in points)
    dx = max_x - min_x
    dy = max_y - min_y
    max_dim = max(dx, dy)
    mid_x = (min_x + max_x) / 2
    mid_y = (min_y + max_y) / 2

    super_p1 = (mid_x - 20 * max_dim, mid_y - max_dim)
    super_p2 = (mid_x, mid_y + 20 * max_dim)
    super_p3 = (mid_x + 20 * max_dim, mid_y - max_dim)
    super_triangle = Triangle(super_p1, super_p2, super_p3)

    triangles = [super_triangle]

    for point in points:
        bad_triangles = []
        for tri in triangles:
            if tri.is_point_in_circumcircle(point):
                bad_triangles.append(tri)
        
        polygon = []
        edge_count = defaultdict(int)
        for tri in bad_triangles:
            for edge in tri.edges:
                sorted_edge = tuple(sorted(edge))
                edge_count[sorted_edge] += 1
        for edge, count in edge_count.items():
            if count == 1:
                polygon.append(edge)
        
        triangles = [tri for tri in triangles if tri not in bad_triangles]
        
        for edge in polygon:
            new_tri = Triangle(edge[0], edge[1], point)
            triangles.append(new_tri)
    
    super_points = {super_p1, super_p2, super_p3}
    final_triangles = []
    for tri in triangles:
        has_super = False
        for p in tri.points:
            if p in super_points:
                has_super = True
                break
        if not has_super:
            final_triangles.append(tri)
    
    return final_triangles

def generate_optimized_roads(points, castle_dict):
    triangles = bowyer_watson(points)
    all_edges = set()
    for tri in triangles:
        for edge in tri.edges:
            sorted_edge = tuple(sorted(edge))
            all_edges.add(sorted_edge)
    
    edge_list = []
    for edge in all_edges:
        p1, p2 = edge
        length = math.hypot(p1[0] - p2[0], p1[1] - p2[1])
        edge_list.append((length, p1, p2))
    edge_list.sort(key=lambda x: x[0])

    point_to_idx = {p: i for i, p in enumerate(points)}
    idx_to_point = {i: p for i, p in enumerate(points)}
    point_connections = defaultdict(int)
    final_edges = []
    uf = UnionFind(len(points))

    for length, p1, p2 in edge_list:
        idx1 = point_to_idx[p1]
        idx2 = point_to_idx[p2]
        if (point_connections[idx1] < CASTLE_MAX_CONNECTIONS and 
            point_connections[idx2] < CASTLE_MAX_CONNECTIONS and 
            not uf.is_connected(idx1, idx2)):
            final_edges.append((p1, p2))
            uf.union(idx1, idx2)
            point_connections[idx1] += 1
            point_connections[idx2] += 1

    for length, p1, p2 in edge_list:
        idx1 = point_to_idx[p1]
        idx2 = point_to_idx[p2]
        if (point_connections[idx1] < CASTLE_MAX_CONNECTIONS and 
            point_connections[idx2] < CASTLE_MAX_CONNECTIONS and 
            (p1, p2) not in final_edges and (p2, p1) not in final_edges):
            final_edges.append((p1, p2))
            point_connections[idx1] += 1
            point_connections[idx2] += 1

    for idx in range(len(points)):
        while point_connections[idx] < CASTLE_MIN_CONNECTIONS:
            p = idx_to_point[idx]
            min_dist = float('inf')
            best_target_idx = -1
            for target_idx in range(len(points)):
                if target_idx == idx:
                    continue
                if point_connections[target_idx] >= CASTLE_MAX_CONNECTIONS:
                    continue
                p_target = idx_to_point[target_idx]
                edge1 = (p, p_target)
                edge2 = (p_target, p)
                if edge1 in final_edges or edge2 in final_edges:
                    continue
                dist = math.hypot(p[0] - p_target[0], p[1] - p_target[1])
                if dist < min_dist:
                    min_dist = dist
                    best_target_idx = target_idx
            if best_target_idx != -1:
                p_target = idx_to_point[best_target_idx]
                final_edges.append((p, p_target))
                point_connections[idx] += 1
                point_connections[best_target_idx] += 1
                uf.union(idx, best_target_idx)
            else:
                break

    roads = []
    for p1, p2 in final_edges:
        castle1 = castle_dict.get(p1)
        castle2 = castle_dict.get(p2)
        if castle1 and castle2:
            roads.append(Road(castle1, castle2))
    return roads

# -------------------------- 游戏实体类 --------------------------
class Castle:
    def __init__(self, x, y, color=COLOR_NEUTRAL, is_neutral=True, initial_army=INITIAL_NEUTRAL_ARMY, team=0, is_fortress=False, is_large=False):
        self.base_x = x
        self.base_y = y
        self.x = x
        self.y = y
        self.color = color
        self.is_neutral = is_neutral
        self.army = initial_army
        # 根据类型设置最大兵力和增长间隔
        if is_large:
            self.max_army = MAX_ARMY_LARGE
            self.grow_interval = ARMY_GROW_INTERVAL_LARGE
        else:
            self.max_army = MAX_ARMY
            self.grow_interval = ARMY_GROW_INTERVAL
        self.last_grow_time = pygame.time.get_ticks()
        self.initial_base_x = x
        self.initial_base_y = y
        self.initial_color = color
        self.initial_is_neutral = is_neutral
        self.initial_army = self.army
        self.team = team
        self.is_fortress = is_fortress
        self.is_large = is_large
        self.initial_is_fortress = is_fortress
        self.initial_is_large = is_large
        self.editor_selected_large_player_idx = 0  # 大城堡列当前选中的玩家颜色索引
    def update(self):
        if self.is_neutral:
            return
        current_time = pygame.time.get_ticks()
        if current_time - self.last_grow_time >= self.grow_interval and self.army < self.max_army:
            self.army += ARMY_GROW_SPEED
            self.last_grow_time = current_time
    def draw(self, screen, scale, offset_x, offset_y):
        current_size = self.get_size(scale)   # 统一使用 get_size 方法
        actual_x = self.base_x * scale + offset_x
        actual_y = self.base_y * scale + offset_y
        if self.is_fortress:
            points = get_octagon_points(actual_x, actual_y, current_size)
        else:
            points = get_hexagon_points(actual_x, actual_y, current_size)
        pygame.draw.polygon(screen, self.color, points)
        pygame.draw.polygon(screen, (0,0,0), points, max(1, int(scale * 2)))
        
        # 大城堡内部绘制圆形
        if self.is_large:
            circle_radius = current_size * 0.4
            pygame.draw.circle(screen, (255,255,255), (int(actual_x), int(actual_y)), int(circle_radius), max(1, int(scale * 2)))
        
        # 队伍数字
        if self.team != 0:
            font_size = int(current_size * 0.5)
            try:
                team_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], font_size)
            except:
                team_font = pygame.font.Font(None, font_size)
            text_surface = team_font.render(str(self.team), True, (255, 255, 255))
            text_rect = text_surface.get_rect(center=(actual_x, actual_y))
            screen.blit(text_surface, text_rect)
    def get_size(self, scale):
        max_size = CASTLE_MAX_SIZE_LARGE if self.is_large else CASTLE_MAX_SIZE
        return (CASTLE_MIN_SIZE + (max_size - CASTLE_MIN_SIZE) * (self.army / self.max_army)) * scale
    def get_actual_pos(self, scale, offset_x, offset_y):
        return (self.base_x * scale + offset_x, self.base_y * scale + offset_y)
    def reset(self):
        self.base_x = self.initial_base_x
        self.base_y = self.initial_base_y
        self.color = self.initial_color
        self.is_neutral = self.initial_is_neutral
        self.army = self.initial_army
        self.last_grow_time = pygame.time.get_ticks()
        self.is_fortress = self.initial_is_fortress
        self.is_large = self.initial_is_large
        if self.is_large:
            self.max_army = MAX_ARMY_LARGE
            self.grow_interval = ARMY_GROW_INTERVAL_LARGE
        else:
            self.max_army = MAX_ARMY
            self.grow_interval = ARMY_GROW_INTERVAL
class Road:
    def __init__(self, castle1, castle2):
        self.castle1 = castle1
        self.castle2 = castle2
        self.base_width = 16
    def get_midpoint(self):
        return ((self.castle1.base_x + self.castle2.base_x) / 2, 
                (self.castle1.base_y + self.castle2.base_y) / 2)
    def get_player_castle_side(self, player_color):
        if player_color is None:
            return -1
        is_castle1_player = (self.castle1.color == player_color)
        is_castle2_player = (self.castle2.color == player_color)
        if is_castle1_player and not is_castle2_player:
            return 0
        elif is_castle2_player and not is_castle1_player:
            return 1
        else:
            return -1
    
    def draw_base(self, screen, scale, offset_x, offset_y):
        x1, y1 = self.castle1.get_actual_pos(scale, offset_x, offset_y)
        x2, y2 = self.castle2.get_actual_pos(scale, offset_x, offset_y)
        actual_width = int(self.base_width * scale)
        pygame.draw.line(screen, COLOR_ROAD, (x1, y1), (x2, y2), actual_width)
    
    def draw(self, screen, scale, offset_x, offset_y, player_color=None, is_selected=False, selected_direction=0, highlight_color=None):
        x1, y1 = self.castle1.get_actual_pos(scale, offset_x, offset_y)
        x2, y2 = self.castle2.get_actual_pos(scale, offset_x, offset_y)
        actual_width = int(self.base_width * scale)
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2

        if is_selected and player_color is not None:
            use_highlight_color = highlight_color if highlight_color else COLOR_ROAD_HIGHLIGHT
            player_side = self.get_player_castle_side(player_color)
            if player_side != -1:
                start_x, start_y = (x1, y1) if player_side == 0 else (x2, y2)
                end_x, end_y = mid_x, mid_y
            else:
                start_x, start_y = (x1, y1) if selected_direction == 0 else (x2, y2)
                end_x, end_y = mid_x, mid_y
            pygame.draw.line(screen, use_highlight_color, (start_x, start_y), (end_x, end_y), actual_width + int(4*scale))
        
        if player_color is not None and (self.castle1.color == player_color or self.castle2.color == player_color):
            actual_arrow_offset = ARROW_OFFSET * scale
            if self.castle1.color == player_color and self.castle2.color == player_color:
                angle1 = math.atan2(y2 - y1, x2 - x1)
                arrow1_x = x1 + actual_arrow_offset * math.cos(angle1)
                arrow1_y = y1 + actual_arrow_offset * math.sin(angle1)
                self._draw_arrow(screen, arrow1_x, arrow1_y, angle1, scale, is_selected, highlight_color)
                
                angle2 = math.atan2(y1 - y2, x1 - x2)
                arrow2_x = x2 + actual_arrow_offset * math.cos(angle2)
                arrow2_y = y2 + actual_arrow_offset * math.sin(angle2)
                self._draw_arrow(screen, arrow2_x, arrow2_y, angle2, scale, is_selected, highlight_color)
            else:
                angle = math.atan2(y2 - y1, x2 - x1) if self.castle1.color == player_color else math.atan2(y1 - y2, x1 - x2)
                self._draw_arrow(screen, mid_x, mid_y, angle, scale, is_selected, highlight_color)
    
    def _draw_arrow(self, screen, x, y, angle, scale, is_selected=False, highlight_color=None):
        arrow_length = 28 * scale if is_selected else 20 * scale
        arrow_angle1 = angle + math.pi * 0.8
        arrow_angle2 = angle - math.pi * 0.8
        p1 = (x + arrow_length * math.cos(arrow_angle1), y + arrow_length * math.sin(arrow_angle1))
        p2 = (x + arrow_length * math.cos(arrow_angle2), y + arrow_length * math.sin(arrow_angle2))
        
        if is_selected and highlight_color:
            arrow_color = highlight_color
        else:
            arrow_color = COLOR_ARROW
        pygame.draw.polygon(screen, arrow_color, [(x, y), p1, p2])
    
    def is_clicked(self, mouse_pos, scale, offset_x, offset_y):
        x1, y1 = self.castle1.get_actual_pos(scale, offset_x, offset_y)
        x2, y2 = self.castle2.get_actual_pos(scale, offset_x, offset_y)
        mx, my = mouse_pos
        actual_width = self.base_width * scale

        numerator = abs((y2 - y1) * mx - (x2 - x1) * my + x2 * y1 - y2 * x1)
        denominator = math.hypot(y2 - y1, x2 - x1)
        if denominator == 0:
            return False
        distance = numerator / denominator

        if distance < actual_width * 1.5:
            min_x = min(x1, x2) - actual_width
            max_x = max(x1, x2) + actual_width
            min_y = min(y1, y2) - actual_width
            max_y = max(y1, y2) + actual_width
            if min_x <= mx <= max_x and min_y <= my <= max_y:
                return True
        return False

class Soldier:
    def __init__(self, start_castle, target_castle, army, color, scale, offset_x, offset_y, team=0):
        self.start = start_castle
        self.target = target_castle
        self.army = army
        self.color = color
        self.team = team  # 新增：队伍编号
        self.base_x = start_castle.base_x
        self.base_y = start_castle.base_y
        self.target_base_x = target_castle.base_x
        self.target_base_y = target_castle.base_y
        dx = self.target_base_x - self.base_x
        dy = self.target_base_y - self.base_y
        self.dir_x = dx / math.hypot(dx, dy) if dx != 0 or dy != 0 else 0
        self.dir_y = dy / math.hypot(dx, dy) if dx != 0 or dy != 0 else 0
    def update(self):
        self.base_x += self.dir_x * SOLDIER_SPEED
        self.base_y += self.dir_y * SOLDIER_SPEED
    def draw(self, screen, scale, offset_x, offset_y):
        actual_x = self.base_x * scale + offset_x
        actual_y = self.base_y * scale + offset_y
        soldier_size = max(SOLDIER_BASE_SIZE, SOLDIER_BASE_SIZE + self.army * SOLDIER_SIZE_PER_ARMY) * scale
        pygame.draw.circle(screen, self.color, (int(actual_x), int(actual_y)), int(soldier_size))
        pygame.draw.circle(screen, (0,0,0), (int(actual_x), int(actual_y)), int(soldier_size), max(1, int(scale * 2)))
    def check_collision(self, castle, scale, offset_x, offset_y):
        actual_x = self.base_x * scale + offset_x
        actual_y = self.base_y * scale + offset_y
        castle_x, castle_y = castle.get_actual_pos(scale, offset_x, offset_y)
        soldier_size = max(SOLDIER_BASE_SIZE, SOLDIER_BASE_SIZE + self.army * SOLDIER_SIZE_PER_ARMY) * scale
        distance = math.hypot(actual_x - castle_x, actual_y - castle_y)
        return distance <= castle.get_size(scale) + soldier_size
    def check_soldier_collision(self, other_soldier, scale):
        # 【修改】同队士兵不碰撞
        if self.color == other_soldier.color or (self.team != 0 and self.team == other_soldier.team):
            return False
        self_size = max(SOLDIER_BASE_SIZE, SOLDIER_BASE_SIZE + self.army * SOLDIER_SIZE_PER_ARMY) * scale
        other_size = max(SOLDIER_BASE_SIZE, SOLDIER_BASE_SIZE + other_soldier.army * SOLDIER_SIZE_PER_ARMY) * scale
        distance = math.hypot(self.base_x - other_soldier.base_x, self.base_y - other_soldier.base_y)
        return distance * scale < (self_size + other_size)

# -------------------------- 主游戏类 --------------------------
class HexCastleGame:
    def __init__(self):
        pygame.init()
        pygame.joystick.init()
        pygame.mixer.init()  # 【新增】初始化混音器
        pygame.key.set_repeat(0)  # 【关键】显式关闭按键重复，确保一次点按仅触发1次KEYDOWN事件
        self.current_resolution_index = 2
        self.screen_width, self.screen_height = RESOLUTIONS[self.current_resolution_index]
        self.is_fullscreen = True  # 修改：默认开启全屏
        self.scale = 1.0
        self.offset_x = 0.0
        self.offset_y = 0.0
        # ========== 新增：音效系统属性 ==========
        self.sfx_volume = DEFAULT_SFX_VOLUME
        self.sound_click = None    # 按钮点击音效
        self.sound_send = None     # 发兵音效
        self.sound_win = None      # 游戏结束/胜利音效
        self._init_sounds()        # 尝试加载音效
        # =======================================
        # 修改：初始化时直接使用全屏模式
        if self.is_fullscreen:
            self.screen = pygame.display.set_mode((self.screen_width, self.screen_height), pygame.FULLSCREEN)
        else:
            self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        self._update_screen_size()
        pygame.display.set_caption("城堡占领游戏")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False
        self.win_team = None  # 【修改】改为获胜队伍
        self.win_players = []  # 【新增】获胜的玩家列表

        self.game_state = GAME_STATE_MODE_SELECT
        self._init_performance_resources()
        self.buttons = {}
        self.color_square_buttons = {}
        self.role_buttons = {}
        self.team_buttons = {}  # 【新增】队伍选择按钮
        self.key_setting_buttons = {}
        # ========== 新增：颜色设置相关属性 ==========
        self.current_edit_color_index = 0  # 当前正在编辑的颜色索引（0-11）
        # 调色盘拖动状态标记
        self.is_dragging_color_picker = False
        self.is_dragging_hue_slider = False
        self.is_dragging_r_slider = False
        self.is_dragging_g_slider = False
        self.is_dragging_b_slider = False
        # 调色盘性能缓存（避免每帧重绘渐变，提升流畅度）
        self.cached_picker_surface = None
        self.cached_picker_hue = -1
        # ===========================================
        
        # 【修改】战斗参与者配置，新增team字段
        self.battle_participants = []
        for i in range(12):
            if i < 4:
                role = "玩家" if i == 0 else "简单"
                self.battle_participants.append({"color_index": i, "role": role, "team": 0})
            else:
                self.battle_participants.append({"color_index": -1, "role": "简单", "team": 0})
        
        # 地图配置
        self.map_min_castle = DEFAULT_CASTLE_MIN
        self.map_max_castle = DEFAULT_CASTLE_MAX
        
        # ========== 新增：游戏模式与堡垒数量 ==========
        self.game_mode = "经典"          # "经典" 或 "扩展"
        self.fortress_count = 0          # 堡垒城堡数量（扩展模式有效）
        self.fortress_min = 0
        self.fortress_max = 25            # 最大可替换的堡垒数量
        # ========== 新增：大城堡数量 ==========
        self.large_count = 0              # 大城堡数量
        self.large_min = 0
        self.large_max = 25
        # ===========================================
        
        # 多玩家操作配置
        self.player_op_config = [
            OP_TYPE_MOUSE,
            OP_TYPE_KEY1,
            OP_TYPE_KEY2,
            OP_TYPE_KEY3
        ]
        # 键盘玩家输入状态（新增虚拟光标相关字段）
        # 键盘玩家输入状态（新增虚拟光标相关字段）
        self.keyboard_input_states = {
            OP_TYPE_KEY1: {
                "selected_road_idx": 0, 
                "selected_direction": 0, 
                "last_input_time": 0,
                "last_send_time": 0,  # 新增：上次出兵时间，防止重复触发
                "cursor_x": BASE_WIDTH // 2,
                "cursor_y": BASE_HEIGHT // 2,
                "show_cursor": True
            },
            OP_TYPE_KEY2: {
                "selected_road_idx": 0, 
                "selected_direction": 0, 
                "last_input_time": 0,
                "last_send_time": 0,
                "cursor_x": BASE_WIDTH // 2,
                "cursor_y": BASE_HEIGHT // 2,
                "show_cursor": True
            },
            OP_TYPE_KEY3: {
                "selected_road_idx": 0, 
                "selected_direction": 0, 
                "last_input_time": 0,
                "last_send_time": 0,
                "cursor_x": BASE_WIDTH // 2,
                "cursor_y": BASE_HEIGHT // 2,
                "show_cursor": True
            }
        }
        # 手柄状态
        self.joysticks = []
        self.joystick_last_input_time = 0
        for i in range(pygame.joystick.get_count()):
            joystick = pygame.joystick.Joystick(i)
            joystick.init()
            self.joysticks.append(joystick)
        
        # AI计时器和队列
        self.ai_attack_timers = {}
        # 简单AI
        self.simple_ai_last_act_time = {}  # 每个颜色的上次执行时间
        # 中等AI
        self.last_medium_ai_check = pygame.time.get_ticks()
        self.last_medium_back_castle_check = pygame.time.get_ticks()
        self.medium_ai_pending_queues = defaultdict(deque)
        self.medium_ai_last_action_time = {}  # 每个颜色的上次执行时间（含前置间隔）
        # 困难AI
        self.last_hard_ai_check = pygame.time.get_ticks()
        self.last_hard_back_castle_check = pygame.time.get_ticks()
        self.hard_ai_pending_queues = defaultdict(deque)
        self.hard_ai_last_action_time = {}
        
        # 鼠标点击状态
        self.last_mouse_click_time = 0
        
        # 游戏实体
        self.castles = []
        self.roads = []
        self.soldiers = []

        # 字体初始化
        try:
            self.default_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], 32)
        except:
            self.default_font = pygame.font.Font(None, 32)
        
        self.update_scale_offset()
        self.reset_game()
        # ========== 新增：自定义地图编辑器相关属性 ==========
        self.editor_placeable_castles = []  # 右侧列表：可放置的城堡类型（新代码不再使用，保留兼容）
        self.editor_selected_type_idx = 0   # 当前选中的放置类型索引（新代码不再使用）
        self.editor_placed_castles = []      # 画布上已放置的城堡
        self.editor_placed_roads = []         # 画布上已放置的道路
        self.editor_selected_castle = None    # 当前选中的城堡（用于连线）
        self.editor_show_menu = False         # 是否显示齿轮菜单
        self.editor_panel_collapsed = False   # 新增：右侧面板是否折叠
        # ========== 新增：两列布局相关属性 ==========
        self.editor_selected_type = "normal_neutral"  # 当前选中的放置类型：normal_neutral, normal_player, fortress_neutral, fortress_player
        self.editor_available_player_indices = []     # 可用玩家颜色索引（去重）
        self.editor_selected_normal_player_idx = 0    # 普通列当前选中的玩家颜色索引
        self.editor_selected_fortress_player_idx = 0  # 堡垒列当前选中的玩家颜色索引
        self.editor_selected_large_player_idx = 0     # 大城堡列当前选中的玩家颜色索引

    def _update_screen_size(self):
        surface = pygame.display.get_surface()
        self.screen_width = surface.get_width()
        self.screen_height = surface.get_height()

    def init_ai_timers(self):
        current_time = pygame.time.get_ticks()
        for p in self.battle_participants:
            if p["color_index"] == -1:
                continue
            color = ALL_COLORS[p["color_index"]]
            if p["role"] != "玩家":
                self.ai_attack_timers[color] = current_time
                if p["role"] == "简单":
                    self.simple_ai_last_act_time[color] = current_time
                elif p["role"] == "中等":
                    self.medium_ai_last_action_time[color] = current_time
                elif p["role"] == "困难":
                    self.hard_ai_last_action_time[color] = current_time
        self.last_medium_ai_check = current_time
        self.last_medium_back_castle_check = current_time
        self.last_hard_ai_check = current_time
        self.last_hard_back_castle_check = current_time
        self.medium_ai_pending_queues.clear()
        self.hard_ai_pending_queues.clear()

    def _generate_random_map(self):
        active_participants = [p for p in self.battle_participants if p["color_index"] != -1]
        if len(active_participants) < 2:
            active_participants = self.battle_participants[:2]
        
        target_count = random.randint(self.map_min_castle, self.map_max_castle)
        target_count = max(target_count, len(active_participants) + 1)
        
        map_width = BASE_WIDTH - MAP_MARGIN * 2
        map_height = BASE_HEIGHT - MAP_MARGIN * 2
        
        points = []
        current_min_dist = 200
        if target_count <= 8:
            current_min_dist = 300
        while len(points) < target_count:
            points = poisson_disk_sampling(map_width, map_height, current_min_dist, target_count)
            current_min_dist -= 15
            if current_min_dist < 100:
                break
        
        points = [(p[0] + MAP_MARGIN, p[1] + MAP_MARGIN) for p in points]
        points = points[:target_count]

        mid_x = BASE_WIDTH / 2
        mid_y = BASE_HEIGHT / 2
        quadrants = {
            "top_left": [p for p in points if p[0] < mid_x and p[1] < mid_y],
            "top_right": [p for p in points if p[0] >= mid_x and p[1] < mid_y],
            "bottom_left": [p for p in points if p[0] < mid_x and p[1] >= mid_y],
            "bottom_right": [p for p in points if p[0] >= mid_x and p[1] >= mid_y],
        }

        quadrant_list = list(quadrants.values())
        random.shuffle(quadrant_list)
        camp_points = []
        for i in range(len(active_participants)):
            quadrant = quadrant_list[i % len(quadrant_list)]
            if quadrant:
                camp_points.append(random.choice(quadrant))
            else:
                camp_points.append(random.choice(points))
        
        camp_points = list(dict.fromkeys(camp_points))
        while len(camp_points) < len(active_participants):
            new_p = random.choice(points)
            if new_p not in camp_points:
                camp_points.append(new_p)

        self.castles = []
        castle_dict = {}
        
        for i, p in enumerate(camp_points):
            participant = active_participants[i]
            color = ALL_COLORS[participant["color_index"]]
            team = participant["team"]
            castle = Castle(
                x=p[0], y=p[1],
                color=color,
                is_neutral=False,
                initial_army=10,
                team=team,
                is_fortress=False   # 初始非堡垒
            )
            self.castles.append(castle)
            castle_dict[p] = castle
        
        for p in points:
            if p in camp_points:
                continue
            neutral_army = random.randint(6, 10)
            castle = Castle(
                x=p[0], y=p[1],
                color=COLOR_NEUTRAL,
                is_neutral=True,
                initial_army=neutral_army,
                team=0,
                is_fortress=False
            )
            self.castles.append(castle)
            castle_dict[p] = castle

        # ========== 扩展模式随机替换为堡垒和大城堡（仅限中立城堡） ==========
        if self.game_mode == "扩展":
            # 获取所有中立城堡的索引
            neutral_indices = [i for i, c in enumerate(self.castles) if c.is_neutral]
            total_neutral = len(neutral_indices)
            # 确定替换数量（不能超过中立城堡总数）
            replace_fortress = min(self.fortress_count, total_neutral)
            replace_large = min(self.large_count, total_neutral - replace_fortress)
            # 随机打乱中立索引
            random.shuffle(neutral_indices)
            # 前 replace_fortress 个设为堡垒
            for idx in neutral_indices[:replace_fortress]:
                self.castles[idx].is_fortress = True
            # 接下来的 replace_large 个设为大型城堡
            for idx in neutral_indices[replace_fortress:replace_fortress+replace_large]:
                self.castles[idx].is_large = True
                # 设置兵力为12
                self.castles[idx].army = 12
        # =======================================================

        self.roads = generate_optimized_roads(points, castle_dict)

    def _start_game_from_editor(self):
        """使用自定义地图数据启动游戏"""
        self.castles = []
        self.roads = []
        self.soldiers = []
        
        # 1. 转换编辑器数据为 Castle 对象
        editor_to_castle_obj = {} # 用于后续建路
        active_colors_in_editor = set()
        
        for data in self.editor_placed_castles:
            castle = Castle(
                x=data["x"], 
                y=data["y"],
                color=data["color"],
                is_neutral=data.get("is_neutral", True),
                initial_army=data.get("army", 8),
                team=data.get("team", 0),
                is_fortress=data.get("is_fortress", False),
                is_large=data.get("is_large", False)
            )
            self.castles.append(castle)
            editor_to_castle_obj[id(data)] = castle
            if not data.get("is_neutral", True):
                active_colors_in_editor.add(data["color"])
        
        # 2. 检查并补充未放置的玩家颜色（随机占中立）
        # 收集战斗设置里的活跃玩家
        required_players = []
        for p in self.battle_participants:
            if p["color_index"] != -1:
                c = ALL_COLORS[p["color_index"]]
                if c not in active_colors_in_editor:
                    required_players.append(p)
        
        # 找中立城堡分配给他们
        neutral_castles = [c for c in self.castles if c.is_neutral]
        random.shuffle(neutral_castles)
        
        assign_idx = 0
        for p in required_players:
            if assign_idx < len(neutral_castles):
                c = neutral_castles[assign_idx]
                c.color = ALL_COLORS[p["color_index"]]
                c.is_neutral = False
                c.army = 10
                c.team = p["team"]
                assign_idx += 1
        
        # 3. 生成道路
        # 先建立一个简单的字典用于查找
        temp_dict = {c: c for c in self.castles} 
        
        for data1, data2 in self.editor_placed_roads:
            # 通过id查找对应的Castle对象
            c1 = editor_to_castle_obj.get(id(data1))
            c2 = editor_to_castle_obj.get(id(data2))
            if c1 and c2:
                self.roads.append(Road(c1, c2))
        
        # 4. 如果编辑器里没修路，或者路太少，自动生成一些保证连通性
        if len(self.roads) < len(self.castles) - 1:
            # 简单的 fallback：用现有点重新跑一遍生成算法的逻辑（略）
            # 这里为了简单，如果没路，至少把相邻的连一下
            pass
        
        # 5. 启动游戏
        self.game_over = False
        self.win_team = None
        self.win_players = []
        self.init_ai_timers()
        for op_type in self.keyboard_input_states:
            self.keyboard_input_states[op_type] = {
                "selected_road_idx": 0,
                "selected_direction": 0,
                "last_input_time": 0,
                "last_send_time": 0,
                "cursor_x": BASE_WIDTH // 2,
                "cursor_y": BASE_HEIGHT // 2,
                "show_cursor": True
            }
        self.joystick_last_input_time = 0
        self.update_scale_offset()
        
        # 关闭菜单并进入游戏
        self.editor_show_menu = False
        self.game_state = GAME_STATE_PLAY
    def _init_sounds(self):
        """初始化音效对象（如果文件不存在则静默失败，不影响游戏运行）"""
        try:
            # 注意：你需要将音效文件放在游戏同目录下，或者修改路径
            # 这里使用 try-except 包裹，防止没有文件时游戏崩溃
            
            # 1. 按钮点击音效 (建议使用短促的 "咔嗒" 声，如 click.wav)
            try:
                self.sound_click = pygame.mixer.Sound("click.wav")
                self.sound_click.set_volume(self.sfx_volume)
            except:
                pass
                
            # 2. 发兵音效 (建议使用短促的 "嗖" 或 "行军" 声，如 send.wav)
            try:
                self.sound_send = pygame.mixer.Sound("send.wav")
                self.sound_send.set_volume(self.sfx_volume)
            except:
                pass
                
            # 3. 游戏结束音效 (建议使用 1-2秒的胜利/号角声，如 win.wav)
            try:
                self.sound_win = pygame.mixer.Sound("win.wav")
                self.sound_win.set_volume(self.sfx_volume)
            except:
                pass
        except:
            # 如果混音器初始化失败，直接忽略
            pass
    
    def _play_sfx(self, sound_obj):
        """安全播放音效的辅助方法"""
        if sound_obj and self.sfx_volume > 0:
            try:
                sound_obj.play()
            except:
                pass
    
    def _update_sfx_volume(self):
        """【修复版】更新缓存系统中所有音效的音量"""
        # 1. 如果你还保留着旧的变量，顺便也更新一下（兼容旧代码）
        if hasattr(self, "sound_click") and self.sound_click:
            self.sound_click.set_volume(self.sfx_volume)
        if hasattr(self, "sound_send") and self.sound_send:
            self.sound_send.set_volume(self.sfx_volume)
        if hasattr(self, "sound_win") and self.sound_win:
            self.sound_win.set_volume(self.sfx_volume)
            
        # 2. 【关键】更新新缓存系统里的所有音效
        if hasattr(self, "_resource_cache") and "sounds" in self._resource_cache:
            for sound_obj in self._resource_cache["sounds"].values():
                try:
                    sound_obj.set_volume(self.sfx_volume)
                except:
                    pass

    # ====================== 【修改】AI分类逻辑：同队视为己方 ======================
    def _classify_ai_castle(self, ai_castle, ai_team):
        connected_roads = [r for r in self.roads if r.castle1 == ai_castle or r.castle2 == ai_castle]
        same_color = []
        same_team = []  # 【新增】同队不同色
        neutral = []
        enemy = []

        for road in connected_roads:
            other_castle = road.castle2 if road.castle1 == ai_castle else road.castle1
            if other_castle.color == ai_castle.color:
                same_color.append(other_castle)
            elif ai_team != 0 and other_castle.team == ai_team:
                same_team.append(other_castle)
            elif other_castle.is_neutral:
                neutral.append(other_castle)
            else:
                enemy.append(other_castle)
        
        base_type = None
        if len(neutral) == 0 and len(enemy) == 0:
            base_type = "后方"
        elif len(enemy) == 0:
            base_type = "扩张"
        else:
            base_type = "前线"
        
        # 根据类型添加后缀
        if ai_castle.is_fortress:
            castle_type = base_type + "堡垒"
        elif ai_castle.is_large:
            castle_type = base_type + "大城堡"
        else:
            castle_type = base_type
        
        return {
            "type": castle_type,          # 可能带后缀
            "base_type": base_type,       # 新增：基础类型
            "same_color": same_color,
            "same_team": same_team,
            "neutral": neutral,
            "enemy": enemy,
            "connected_roads": connected_roads
        }

    def _send_ai_soldier(self, from_castle, to_castle):
        if from_castle.army < 2:
            return False
        send_army = max(1, int(from_castle.army * 0.5))
        if from_castle.army - send_army < 1:
            send_army = max(1, from_castle.army - 1)
        from_castle.army -= send_army
        self.soldiers.append(Soldier(
            from_castle, to_castle, send_army,
            from_castle.color, self.scale, self.offset_x, self.offset_y,
            team=from_castle.team
        ))
        return True

    def update_scale_offset(self):
        self._update_screen_size()
        scale_x = (self.screen_width * SAFE_SCALE_FACTOR) / BASE_WIDTH
        scale_y = (self.screen_height * SAFE_SCALE_FACTOR) / BASE_HEIGHT
        self.scale = min(scale_x, scale_y)
        self.offset_x = (self.screen_width - BASE_WIDTH * self.scale) / 2
        self.offset_y = (self.screen_height - BASE_HEIGHT * self.scale) / 2

    def get_player_roads(self, player_color):
        if not player_color:
            return []
        return [r for r in self.roads if r.castle1.color == player_color or r.castle2.color == player_color]

    def get_road_at_cursor(self, op_type, scale, offset_x, offset_y):
        """
        根据虚拟光标位置检测选中的道路
        :param op_type: 操作类型（OP_TYPE_KEY1/KEY2/KEY3）
        :param scale: 当前缩放比例
        :param offset_x: X偏移量
        :param offset_y: Y偏移量
        :return: (选中的道路, 道路索引)，未选中返回(None, 0)
        """
        cursor_state = self.keyboard_input_states.get(op_type)
        if not cursor_state:
            return None, 0
        
        # 转换基础分辨率光标到屏幕实际坐标
        cursor_screen_x = cursor_state["cursor_x"] * scale + offset_x
        cursor_screen_y = cursor_state["cursor_y"] * scale + offset_y
        
        # 获取当前操作类型对应的玩家颜色
        player_idx = -1
        for idx, config in enumerate(self.player_op_config):
            if config == op_type:
                player_idx = idx
                break
        if player_idx == -1 or self.battle_participants[player_idx]["color_index"] == -1:
            return None, 0
        player_color = ALL_COLORS[self.battle_participants[player_idx]["color_index"]]
        
        # 检测光标是否落在玩家道路上
        player_roads = self.get_player_roads(player_color)
        for idx, road in enumerate(player_roads):
            if road.is_clicked((cursor_screen_x, cursor_screen_y), scale, offset_x, offset_y):
                return road, idx
        return None, 0

    def move_virtual_cursor(self, op_type, direction):
        """
        移动指定操作类型的虚拟光标（带输入冷却）
        :param op_type: 操作类型（OP_TYPE_KEY1/KEY2/KEY3）
        :param direction: 移动方向（up/down/left/right）
        """
        cursor_state = self.keyboard_input_states.get(op_type)
        if not cursor_state:
            return
        
        # 输入冷却，防止光标快速漂移
        current_time = pygame.time.get_ticks()
        if current_time - cursor_state["last_input_time"] < VIRTUAL_CURSOR_INPUT_COOLDOWN:
            return
        cursor_state["last_input_time"] = current_time
        
        # 移动光标（限制在基础分辨率范围内）
        if direction == 'up':
            cursor_state["cursor_y"] = max(0, cursor_state["cursor_y"] - VIRTUAL_CURSOR_SPEED)
        elif direction == 'down':
            cursor_state["cursor_y"] = min(BASE_HEIGHT, cursor_state["cursor_y"] + VIRTUAL_CURSOR_SPEED)
        elif direction == 'left':
            cursor_state["cursor_x"] = max(0, cursor_state["cursor_x"] - VIRTUAL_CURSOR_SPEED)
        elif direction == 'right':
            cursor_state["cursor_x"] = min(BASE_WIDTH, cursor_state["cursor_x"] + VIRTUAL_CURSOR_SPEED)
        
        # 移动后更新选中的道路索引
        _, new_idx = self.get_road_at_cursor(op_type, self.scale, self.offset_x, self.offset_y)
        if new_idx >= 0:
            cursor_state["selected_road_idx"] = new_idx

    def handle_keyboard_send(self, op_type):
        """处理键盘发兵操作（带冷却防重复，且方向与高亮一致）"""
        current_time = pygame.time.get_ticks()
        input_state = self.keyboard_input_states.get(op_type)
        
        # 1. 校验基础状态
        if not input_state:
            return
        # 2. 检查发兵冷却：未到冷却时间直接返回
        if current_time - input_state["last_send_time"] < SEND_COOLDOWN:
            return
        
        # 3. 获取当前玩家信息
        player_idx = -1
        for idx, config in enumerate(self.player_op_config):
            if config == op_type:
                player_idx = idx
                break
        if player_idx == -1 or self.battle_participants[player_idx]["color_index"] == -1:
            return
        player_color = ALL_COLORS[self.battle_participants[player_idx]["color_index"]]
        
        # 4. 获取选中的道路
        player_roads = self.get_player_roads(player_color)
        if not player_roads:
            return
        selected_road_idx = input_state["selected_road_idx"]
        if selected_road_idx >= len(player_roads):
            selected_road_idx = 0
            input_state["selected_road_idx"] = 0
        selected_road = player_roads[selected_road_idx]
        
        # 5. 【关键修改】根据光标位置动态确定发兵方向（与高亮逻辑完全一致）
        from_castle = None
        to_castle = None
        
        # 获取当前光标在基础分辨率下的坐标
        cursor_x = input_state["cursor_x"]
        cursor_y = input_state["cursor_y"]
        
        # 计算光标到两个城堡的距离
        dist1 = math.hypot(cursor_x - selected_road.castle1.base_x, cursor_y - selected_road.castle1.base_y)
        dist2 = math.hypot(cursor_x - selected_road.castle2.base_x, cursor_y - selected_road.castle2.base_y)
        
        # 判断道路归属情况
        is_castle1_own = selected_road.castle1.color == player_color
        is_castle2_own = selected_road.castle2.color == player_color
        
        if is_castle1_own and is_castle2_own:
            # 【核心修复】两个都是己方城堡：完全根据光标距离决定出兵方向
            # 光标离 castle1 近 → 从 castle1 出兵到 castle2
            # 光标离 castle2 近 → 从 castle2 出兵到 castle1
            from_castle = selected_road.castle1 if dist1 < dist2 else selected_road.castle2
            to_castle = selected_road.castle2 if dist1 < dist2 else selected_road.castle1
        elif is_castle1_own:
            # 只有 castle1 是己方：从 castle1 出兵
            from_castle = selected_road.castle1
            to_castle = selected_road.castle2
        elif is_castle2_own:
            # 只有 castle2 是己方：从 castle2 出兵
            from_castle = selected_road.castle2
            to_castle = selected_road.castle1
        else:
            # 理论上不会走到这里（player_roads 只包含己方道路）
            return
        
        # 6. 校验兵力并创建士兵
        if from_castle and from_castle.army >= 2:  # 确保兵力足够（至少留1兵）
            send_army = max(1, int(from_castle.army * 0.5))
            if from_castle.army - send_army < 1:
                send_army = from_castle.army - 1
            
            # 扣减兵力并创建士兵
            from_castle.army -= send_army
            self.soldiers.append(Soldier(
                from_castle, to_castle, send_army,
                from_castle.color, self.scale, self.offset_x, self.offset_y,
                team=from_castle.team
            ))
            
            # 7. 更新上次发兵时间，触发冷却
            input_state["last_send_time"] = current_time
            self._play_cached_sound("send") # 【新增】发兵音效

    def find_road_in_direction(self, player_roads, current_road, direction):
        # 保留原方法，兼容可能的旧逻辑（实际不再使用）
        if not player_roads or current_road not in player_roads:
            return 0
        
        current_idx = player_roads.index(current_road)
        current_mid = current_road.get_midpoint()
        best_idx = current_idx
        best_score = float('inf')
        
        for idx, road in enumerate(player_roads):
            if road == current_road:
                continue
            mid = road.get_midpoint()
            dx = mid[0] - current_mid[0]
            dy = mid[1] - current_mid[1]
            valid = False
            if direction == 'up':
                if dy < -24:
                    valid = True
                    score = abs(dy) + abs(dx) * 0.5
            elif direction == 'down':
                if dy > 24:
                    valid = True
                    score = abs(dy) + abs(dx) * 0.5
            elif direction == 'left':
                if dx < -24:
                    valid = True
                    score = abs(dx) + abs(dy) * 0.5
            elif direction == 'right':
                if dx > 24:
                    valid = True
                    score = abs(dx) + abs(dy) * 0.5
            
            if valid and score < best_score:
                best_score = score
                best_idx = idx
        
        return max(0, min(best_idx, len(player_roads) - 1))

    def get_all_players(self):
        players = []
        for i in range(4):
            p = self.battle_participants[i]
            if p["color_index"] == -1 or p["role"] != "玩家":
                continue
            players.append({
                "index": i,
                "color": ALL_COLORS[p["color_index"]],
                "op_type": self.player_op_config[i]
            })
        return players

    def get_mouse_player(self):
        for i in range(4):
            if self.player_op_config[i] == OP_TYPE_MOUSE:
                p = self.battle_participants[i]
                if p["color_index"] != -1 and p["role"] == "玩家":
                    return {"color": ALL_COLORS[p["color_index"]]}
        return None

    def reset_game(self):
        self._generate_random_map()
        self.soldiers = []
        self.game_over = False
        self.win_team = None
        self.win_players = []
        self.init_ai_timers()
        for op_type in self.keyboard_input_states:
            self.keyboard_input_states[op_type] = {
                "selected_road_idx": 0,
                "selected_direction": 0,
                "last_input_time": 0,
                "last_send_time": 0,
                "cursor_x": BASE_WIDTH // 2,
                "cursor_y": BASE_HEIGHT // 2,
                "show_cursor": True
            }
        self.joystick_last_input_time = 0
        self.update_scale_offset()

    def set_resolution(self, index):
        if 0 <= index < len(RESOLUTIONS):
            self.current_resolution_index = index
            new_width, new_height = RESOLUTIONS[index]
            if self.is_fullscreen:
                self.screen = pygame.display.set_mode((new_width, new_height), pygame.FULLSCREEN)
            else:
                self.screen = pygame.display.set_mode((new_width, new_height))
            self._update_screen_size()
            self.update_scale_offset()

    def toggle_fullscreen(self):
        self.is_fullscreen = not self.is_fullscreen
        if self.is_fullscreen:
            self.screen = pygame.display.set_mode((self.screen_width, self.screen_height), pygame.FULLSCREEN)
        else:
            self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        self._update_screen_size()
        self.update_scale_offset()

    def draw_button(self, text, center_x, center_y, button_id, width=None, height=None, is_active=False, bg_color_override=None, disabled=False):
        base_height = self.screen_height
        if width is None:
            width = int(base_height * 0.35)
        if height is None:
            height = int(base_height * 0.07)
        
        mouse_pos = pygame.mouse.get_pos()
        button_rect = pygame.Rect(0, 0, width, height)
        button_rect.center = (center_x, center_y)
        
        is_hovered = button_rect.collidepoint(mouse_pos) if not disabled else False
        if disabled:
            bg_color = COLOR_DISABLED
        elif bg_color_override:
            bg_color = bg_color_override
        elif is_active:
            bg_color = COLOR_BUTTON_ACTIVE
        elif is_hovered:
            bg_color = COLOR_BUTTON_HOVER
        else:
            bg_color = COLOR_BUTTON_BG
        
        pygame.draw.rect(self.screen, bg_color, button_rect, border_radius=8)
        pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, button_rect, max(1, int(base_height * 0.003)), border_radius=8)
        
        font_size = int(height * 0.6)
        try:
            button_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], font_size)
        except:
            button_font = pygame.font.Font(None, font_size)
        
        text_color = (100, 100, 100) if disabled else COLOR_SELECT_TEXT
        text_surface = button_font.render(text, True, text_color)
        text_rect = text_surface.get_rect(center=(center_x, center_y))
        self.screen.blit(text_surface, text_rect)
        
        self.buttons[button_id] = {"rect": button_rect, "disabled": disabled}
        return is_hovered and not disabled

    def draw_icon_button(self, icon_type, center_x, center_y, size, button_id, disabled=False):
        button_rect = pygame.Rect(0, 0, size, size)
        button_rect.center = (center_x, center_y)
        mouse_pos = pygame.mouse.get_pos()
        is_hovered = button_rect.collidepoint(mouse_pos) if not disabled else False
        
        bg_color = COLOR_DISABLED if disabled else (COLOR_BUTTON_HOVER if is_hovered else COLOR_BUTTON_BG)
        pygame.draw.rect(self.screen, bg_color, button_rect, border_radius=6)
        pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, button_rect, 2, border_radius=6)
        
        # 绘制图标
        icon_color = (100, 100, 100) if disabled else COLOR_SELECT_TEXT
        pad = size * 0.2
        if icon_type == OP_TYPE_MOUSE:
            # 鼠标图标
            body_rect = pygame.Rect(center_x - size*0.15, center_y - size*0.2, size*0.3, size*0.45)
            pygame.draw.rect(self.screen, icon_color, body_rect, border_radius=4)
            pygame.draw.polygon(self.screen, icon_color, [
                (center_x - size*0.15, center_y + size*0.25),
                (center_x, center_y + size*0.35),
                (center_x + size*0.15, center_y + size*0.25)
            ])
            pygame.draw.line(self.screen, COLOR_BACKGROUND, (center_x, center_y - size*0.2), (center_x, center_y + size*0.05), 2)
        elif icon_type.startswith("键盘"):
            # 键盘图标
            key_rect = pygame.Rect(center_x - size*0.35, center_y - size*0.2, size*0.7, size*0.4)
            pygame.draw.rect(self.screen, icon_color, key_rect, 2, border_radius=3)
            key_size = size*0.12
            key_pad = size*0.03
            # 方向键
            pygame.draw.rect(self.screen, icon_color, pygame.Rect(center_x - key_size/2, center_y - size*0.15 - key_size/2, key_size, key_size), border_radius=2)
            pygame.draw.rect(self.screen, icon_color, pygame.Rect(center_x - key_size - key_pad, center_y - key_size/2, key_size, key_size), border_radius=2)
            pygame.draw.rect(self.screen, icon_color, pygame.Rect(center_x + key_pad, center_y - key_size/2, key_size, key_size), border_radius=2)
            pygame.draw.rect(self.screen, icon_color, pygame.Rect(center_x - key_size/2, center_y + size*0.15 - key_size/2, key_size, key_size), border_radius=2)
            # 空格/出兵键
            pygame.draw.rect(self.screen, icon_color, pygame.Rect(center_x - size*0.25, center_y + size*0.1, size*0.5, size*0.08), border_radius=2)
        
        self.key_setting_buttons[button_id] = {"rect": button_rect, "disabled": disabled}
        return is_hovered and not disabled

    # -------------------------- 界面绘制方法 --------------------------
    def draw_mode_select(self):
        self.screen.fill(COLOR_BACKGROUND)
        self.buttons.clear()
        screen_center_x = self.screen_width // 2
        screen_center_y = self.screen_height // 2
        base_height = self.screen_height
        
        title_font_size = int(base_height * 0.08)
        try:
            title_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], title_font_size)
        except:
            title_font = pygame.font.Font(None, title_font_size)
        
        title_text = title_font.render("城堡占领游戏", True, COLOR_SELECT_TEXT)
        title_rect = title_text.get_rect(center=(screen_center_x, screen_center_y - int(base_height * 0.25)))
        self.screen.blit(title_text, title_rect)
        
        button_spacing = int(base_height * 0.12)
        self.draw_button("开始游戏", screen_center_x, screen_center_y - button_spacing//2, "start_game")
        self.draw_button("设置", screen_center_x, screen_center_y + button_spacing//2, "settings")
        self.draw_button("退出", screen_center_x, screen_center_y + button_spacing * 1.5, "quit_game")
        
        pygame.display.flip()

    def draw_game_mode_select(self):
        """绘制经典/扩展模式选择界面"""
        self.screen.fill(COLOR_BACKGROUND)
        self.buttons.clear()
        screen_center_x = self.screen_width // 2
        screen_center_y = self.screen_height // 2
        base_height = self.screen_height
        
        title_font_size = int(base_height * 0.08)
        try:
            title_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], title_font_size)
        except:
            title_font = pygame.font.Font(None, title_font_size)
        
        title_text = title_font.render("选择游戏模式", True, COLOR_SELECT_TEXT)
        title_rect = title_text.get_rect(center=(screen_center_x, screen_center_y - int(base_height * 0.25)))
        self.screen.blit(title_text, title_rect)
        
        button_spacing = int(base_height * 0.12)
        self.draw_button("经典模式", screen_center_x, screen_center_y - button_spacing//2, "mode_classic")
        self.draw_button("扩展模式", screen_center_x, screen_center_y + button_spacing//2, "mode_expansion")
        self.draw_button("返回", screen_center_x, screen_center_y + button_spacing * 1.5, "back_to_main")
        
        pygame.display.flip()

    # ====================== 【修改】设置战斗界面：添加队伍选择圆圈 ======================
    def draw_battle_setup(self):
        self.screen.fill(COLOR_BACKGROUND)
        self.buttons.clear()
        self.color_square_buttons.clear()
        self.role_buttons.clear()
        self.team_buttons.clear()
        
        screen_center_x = self.screen_width // 2
        screen_center_y = self.screen_height // 2
        base_height = self.screen_height
        
        back_button_width = int(base_height * 0.15)
        back_button_height = int(base_height * 0.07)
        back_center_x = 30 + back_button_width // 2
        back_center_y = 30 + back_button_height // 2
        self.draw_button("← 返回", back_center_x, back_center_y, 
                        "back_to_main", width=back_button_width, height=back_button_height)
        # ========== 新增：右上角颜色设置入口按钮 ==========
        color_setting_button_size = int(base_height * 0.08)
        color_button_center_x = self.screen_width - 30 - color_setting_button_size // 2
        color_button_center_y = 30 + color_setting_button_size // 2
        color_button_rect = pygame.Rect(0, 0, color_setting_button_size, color_setting_button_size)
        color_button_rect.center = (color_button_center_x, color_button_center_y)
        
        mouse_pos = pygame.mouse.get_pos()
        is_color_button_hovered = color_button_rect.collidepoint(mouse_pos)
        
        # 绘制彩虹边框+调色盘图标，醒目易识别
        rainbow_colors = [(255,0,0), (255,255,0), (0,255,0), (0,255,255), (0,0,255), (255,0,255)]
        for i, c in enumerate(rainbow_colors):
            angle_start = math.pi * 2 * i / len(rainbow_colors)
            angle_end = math.pi * 2 * (i+1) / len(rainbow_colors)
            pygame.draw.arc(self.screen, c, color_button_rect.inflate(10,10), angle_start, angle_end, 6)
        # 按钮主体
        pygame.draw.rect(self.screen, (255,255,255), color_button_rect, border_radius=6)
        pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, color_button_rect, max(1, int(base_height * 0.004)), border_radius=6)
        # 调色盘小图标
        icon_radius = color_setting_button_size * 0.3
        pygame.draw.circle(self.screen, (100,100,255), (color_button_center_x - icon_radius*0.6, color_button_center_y), icon_radius*0.7)
        pygame.draw.circle(self.screen, (255,100,100), (color_button_center_x + icon_radius*0.6, color_button_center_y), icon_radius*0.7)
        
        # 把按钮加入检测字典
        self.buttons["color_settings"] = {"rect": color_button_rect, "disabled": False}
        # ===========================================
        
        title_font_size = int(base_height * 0.08)
        try:
            title_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], title_font_size)
        except:
            title_font = pygame.font.Font(None, title_font_size)
        
        title_text = title_font.render("设置战斗", True, COLOR_SELECT_TEXT)
        title_rect = title_text.get_rect(center=(screen_center_x, screen_center_y - int(base_height * 0.32)))
        self.screen.blit(title_text, title_rect)
        
        square_size = int(base_height * 0.1)
        square_spacing_x = int(base_height * 0.03)
        square_spacing_y = int(base_height * 0.1)  # 【改进1】加大行间距避免重叠
        cols = 6
        rows = 2
        total_width = square_size * cols + square_spacing_x * (cols - 1)
        start_x = screen_center_x - total_width // 2 + square_size // 2
        start_y = screen_center_y - int(base_height * 0.12)
        
        info_font_size = int(base_height * 0.03)
        try:
            info_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], info_font_size)
        except:
            info_font = pygame.font.Font(None, info_font_size)
        
        for i in range(12):
            col = i % cols
            row = i // cols
            x = start_x + col * (square_size + square_spacing_x)
            y = start_y + row * (square_size + square_spacing_y + int(base_height * 0.05))
            
            participant = self.battle_participants[i]
            color_idx = participant["color_index"]
            role = participant["role"]
            team = participant["team"]
            
            # 【新增】绘制队伍选择圆圈（在方块上方）
            circle_radius = int(base_height * 0.025)
            circle_y = y - square_size//2 - int(base_height * 0.04)
            circle_rect = pygame.Rect(0, 0, circle_radius * 2, circle_radius * 2)
            circle_rect.center = (x, circle_y)
            
            mouse_pos = pygame.mouse.get_pos()
            is_circle_hovered = circle_rect.collidepoint(mouse_pos)
            
            # 绘制圆圈背景
            circle_bg_color = COLOR_TEAM_CIRCLE_BG
            if is_circle_hovered and color_idx != -1:
                circle_bg_color = tuple(min(255, c + 30) for c in circle_bg_color)
            pygame.draw.circle(self.screen, circle_bg_color, (x, circle_y), circle_radius)
            pygame.draw.circle(self.screen, COLOR_TEAM_CIRCLE_BORDER, (x, circle_y), circle_radius, max(1, int(base_height * 0.003)))
            
            # 绘制队伍数字
            if color_idx != -1:
                team_text = str(team) if team != 0 else ""
                team_surface = info_font.render(team_text, True, COLOR_SELECT_TEXT)
                team_text_rect = team_surface.get_rect(center=(x, circle_y))
                self.screen.blit(team_surface, team_text_rect)
                self.team_buttons[f"team_{i}"] = {"rect": circle_rect, "index": i}
            
            # 绘制颜色方块
            square_rect = pygame.Rect(0, 0, square_size, square_size)
            square_rect.center = (x, y)
            
            is_square_hovered = square_rect.collidepoint(mouse_pos)
            
            if color_idx == -1:
                bg_color = COLOR_TRANSPARENT_BG
                border_color = COLOR_TRANSPARENT_BORDER
            else:
                bg_color = ALL_COLORS[color_idx]
                border_color = COLOR_BUTTON_BORDER
            
            if is_square_hovered:
                bg_color = tuple(min(255, c + 30) for c in bg_color)
            
            pygame.draw.rect(self.screen, bg_color, square_rect, border_radius=8)
            pygame.draw.rect(self.screen, border_color, square_rect, max(1, int(base_height * 0.004)), border_radius=8)
            self.color_square_buttons[f"color_{i}"] = {"rect": square_rect, "index": i}
            
            # 【改进2】设置界面方块中心绘制队伍数字
            if color_idx != -1 and team != 0:
                team_font_size = int(base_height * 0.06)
                try:
                    team_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], team_font_size)
                except:
                    team_font = pygame.font.Font(None, team_font_size)
                team_text = team_font.render(str(team), True, (255, 255, 255))  # 白色更醒目
                team_text_rect = team_text.get_rect(center=(x, y))
                self.screen.blit(team_text, team_text_rect)
            
            if color_idx != -1:
                name_text = info_font.render(COLOR_NAMES[color_idx], True, COLOR_SELECT_TEXT)
                name_rect = name_text.get_rect(center=(x, y + square_size//2 + int(base_height * 0.015)))
                self.screen.blit(name_text, name_rect)
            
            # 绘制角色按钮
            role_button_width = int(base_height * 0.09)
            role_button_height = int(base_height * 0.04)
            role_button_rect = pygame.Rect(0, 0, role_button_width, role_button_height)
            role_button_rect.center = (x, y + square_size//2 + int(base_height * 0.055))
            
            if color_idx != -1:
                role_is_hovered = role_button_rect.collidepoint(mouse_pos)
                if role == "玩家":
                    role_bg_color = COLOR_BUTTON_BG
                else:
                    role_bg_color = DIFFICULTY_COLORS.get(role, COLOR_DIFFICULTY_BUTTON)
                if role_is_hovered:
                    role_bg_color = tuple(max(0, c - 30) for c in role_bg_color)
                
                pygame.draw.rect(self.screen, role_bg_color, role_button_rect, border_radius=4)
                pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, role_button_rect, max(1, int(base_height * 0.002)), border_radius=4)
                role_text = info_font.render(role, True, COLOR_SELECT_TEXT)
                role_text_rect = role_text.get_rect(center=role_button_rect.center)
                self.screen.blit(role_text, role_text_rect)
                self.role_buttons[f"role_{i}"] = {"rect": role_button_rect, "index": i}
        
        active_count = sum(1 for p in self.battle_participants if p["color_index"] != -1)
        can_proceed = active_count >= 2
        
        hint_font_size = int(base_height * 0.03)
        try:
            hint_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], hint_font_size)
        except:
            hint_font = pygame.font.Font(None, hint_font_size)
        
        if not can_proceed:
            hint_text = hint_font.render(f"至少需要2个颜色方块才能继续（当前：{active_count}个）", True, (200, 50, 50))
            hint_rect = hint_text.get_rect(center=(screen_center_x, screen_center_y + int(base_height * 0.18)))
            self.screen.blit(hint_text, hint_rect)
        
        # 队伍说明
        team_hint_text = hint_font.render("点击圆圈切换队伍（0=无队伍，1-6=队伍编号）", True, (100, 100, 100))
        team_hint_rect = team_hint_text.get_rect(center=(screen_center_x, screen_center_y + int(base_height * 0.22)))
        self.screen.blit(team_hint_text, team_hint_rect)
        
        next_button_y = screen_center_y + int(base_height * 0.3)
        if can_proceed:
            self.draw_button("下一步", screen_center_x, next_button_y, "next_to_map_setup")
        else:
            self.draw_button("下一步", screen_center_x, next_button_y, "next_to_map_setup_disabled", 
                           bg_color_override=(180, 180, 180), disabled=True)
        
        pygame.display.flip()

    def draw_map_setup(self):
        self.screen.fill(COLOR_BACKGROUND)
        self.buttons.clear()
        screen_center_x = self.screen_width // 2
        screen_center_y = self.screen_height // 2
        base_height = self.screen_height
        
        back_button_width = int(base_height * 0.15)
        back_button_height = int(base_height * 0.07)
        back_center_x = 30 + back_button_width // 2
        back_center_y = 30 + back_button_height // 2
        self.draw_button("← 返回", back_center_x, back_center_y, 
                        "back_to_battle_setup", width=back_button_width, height=back_button_height)
        
        title_font_size = int(base_height * 0.08)
        try:
            title_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], title_font_size)
        except:
            title_font = pygame.font.Font(None, title_font_size)
        
        title_text = title_font.render("地图规模设置", True, COLOR_SELECT_TEXT)
        title_rect = title_text.get_rect(center=(screen_center_x, screen_center_y - int(base_height * 0.25)))
        self.screen.blit(title_text, title_rect)
        
        small_button_width = int(base_height * 0.08)
        small_button_height = int(base_height * 0.07)
        label_font_size = int(base_height * 0.045)
        try:
            label_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], label_font_size)
        except:
            label_font = pygame.font.Font(None, label_font_size)
        
        # 左侧列坐标
        left_x = screen_center_x - int(base_height * 0.3)
        # 右侧列坐标（扩展模式用）
        right_x = screen_center_x + int(base_height * 0.2)
        row_spacing = int(base_height * 0.1)
        
        # ----- 左侧列：最小城堡数量 -----
        min_label_y = screen_center_y - row_spacing
        min_label_text = label_font.render("最小城堡数量", True, COLOR_SELECT_TEXT)
        min_label_rect = min_label_text.get_rect(center=(left_x, min_label_y - int(base_height * 0.03)))
        self.screen.blit(min_label_text, min_label_rect)
        self.draw_button("-", left_x, min_label_y, "min_castle_sub", 
                        width=small_button_width, height=small_button_height)
        min_value_text = label_font.render(str(self.map_min_castle), True, COLOR_SELECT_TEXT)
        min_value_rect = min_value_text.get_rect(center=(left_x + int(base_height * 0.12), min_label_y))
        self.screen.blit(min_value_text, min_value_rect)
        self.draw_button("+", left_x + int(base_height * 0.24), min_label_y, "min_castle_add", 
                        width=small_button_width, height=small_button_height)
        
        # ----- 左侧列：最大城堡数量 -----
        max_label_y = screen_center_y + row_spacing
        max_label_text = label_font.render("最大城堡数量", True, COLOR_SELECT_TEXT)
        max_label_rect = max_label_text.get_rect(center=(left_x, max_label_y - int(base_height * 0.03)))
        self.screen.blit(max_label_text, max_label_rect)
        self.draw_button("-", left_x, max_label_y, "max_castle_sub", 
                        width=small_button_width, height=small_button_height)
        max_value_text = label_font.render(str(self.map_max_castle), True, COLOR_SELECT_TEXT)
        max_value_rect = max_value_text.get_rect(center=(left_x + int(base_height * 0.12), max_label_y))
        self.screen.blit(max_value_text, max_value_rect)
        self.draw_button("+", left_x + int(base_height * 0.24), max_label_y, "max_castle_add", 
                        width=small_button_width, height=small_button_height)
        
        # ========== 扩展模式下的右侧列 ==========
        if self.game_mode == "扩展":
            # 堡垒城堡数量
            fortress_label_y = screen_center_y - row_spacing
            fortress_label_text = label_font.render("堡垒城堡数量", True, COLOR_SELECT_TEXT)
            fortress_label_rect = fortress_label_text.get_rect(center=(right_x, fortress_label_y - int(base_height * 0.03)))
            self.screen.blit(fortress_label_text, fortress_label_rect)
            self.draw_button("-", right_x, fortress_label_y, "fortress_sub", 
                            width=small_button_width, height=small_button_height)
            fortress_value_text = label_font.render(str(self.fortress_count), True, COLOR_SELECT_TEXT)
            fortress_value_rect = fortress_value_text.get_rect(center=(right_x + int(base_height * 0.12), fortress_label_y))
            self.screen.blit(fortress_value_text, fortress_value_rect)
            self.draw_button("+", right_x + int(base_height * 0.24), fortress_label_y, "fortress_add", 
                            width=small_button_width, height=small_button_height)
            
            # 大城堡数量
            large_label_y = screen_center_y + row_spacing
            large_label_text = label_font.render("大城堡数量", True, COLOR_SELECT_TEXT)
            large_label_rect = large_label_text.get_rect(center=(right_x, large_label_y - int(base_height * 0.03)))
            self.screen.blit(large_label_text, large_label_rect)
            self.draw_button("-", right_x, large_label_y, "large_sub", 
                            width=small_button_width, height=small_button_height)
            large_value_text = label_font.render(str(self.large_count), True, COLOR_SELECT_TEXT)
            large_value_rect = large_value_text.get_rect(center=(right_x + int(base_height * 0.12), large_label_y))
            self.screen.blit(large_value_text, large_value_rect)
            self.draw_button("+", right_x + int(base_height * 0.24), large_label_y, "large_add", 
                            width=small_button_width, height=small_button_height)
        # ===================================================
        
        hint_font_size = int(base_height * 0.03)
        try:
            hint_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], hint_font_size)
        except:
            hint_font = pygame.font.Font(None, hint_font_size)
        hint_text = hint_font.render(f"范围限制：{MAP_CASTLE_ABSOLUTE_MIN} - {MAP_CASTLE_ABSOLUTE_MAX}个，最小数量不能大于最大数量", 
                                    True, (100, 100, 100))
        hint_rect = hint_text.get_rect(center=(screen_center_x, screen_center_y + int(base_height * 0.2)))
        self.screen.blit(hint_text, hint_rect)
        
        self.draw_button("开始游戏", screen_center_x - int(base_height * 0.2), screen_center_y + int(base_height * 0.3), "start_game", 
                        width=int(base_height * 0.3), height=int(base_height * 0.08))
        self.draw_button("自定义地图", screen_center_x + int(base_height * 0.2), screen_center_y + int(base_height * 0.3), "open_map_editor", 
                        width=int(base_height * 0.3), height=int(base_height * 0.08))
        
        pygame.display.flip()

    def draw_settings(self):
        self.screen.fill(COLOR_BACKGROUND)
        self.buttons.clear()
        screen_center_x = self.screen_width // 2
        screen_center_y = self.screen_height // 2
        base_height = self.screen_height
        
        title_font_size = int(base_height * 0.08)
        try:
            title_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], title_font_size)
        except:
            title_font = pygame.font.Font(None, title_font_size)
        
        title_text = title_font.render("设置", True, COLOR_SELECT_TEXT)
        title_rect = title_text.get_rect(center=(screen_center_x, screen_center_y - int(base_height * 0.25)))
        self.screen.blit(title_text, title_rect)
        
        button_spacing = int(base_height * 0.12)
        self.draw_button("分辨率设置", screen_center_x, screen_center_y - button_spacing, "resolution_settings")
        self.draw_button("按键设置", screen_center_x, screen_center_y, "key_settings")
        self.draw_button("音效", screen_center_x, screen_center_y + button_spacing, "sound_settings") # 【新增】
        self.draw_button("返回主菜单", screen_center_x, screen_center_y + button_spacing * 2, "back_to_menu")
        
        pygame.display.flip()

    def draw_resolution_settings(self):
        self.screen.fill(COLOR_BACKGROUND)
        self.buttons.clear()
        screen_center_x = self.screen_width // 2
        screen_center_y = self.screen_height // 2
        base_height = self.screen_height
        
        back_button_width = int(base_height * 0.15)
        back_button_height = int(base_height * 0.07)
        back_center_x = 30 + back_button_width // 2
        back_center_y = 30 + back_button_height // 2
        self.draw_button("← 返回", back_center_x, back_center_y, 
                        "back_to_settings", width=back_button_width, height=back_button_height)
        
        title_font_size = int(base_height * 0.08)
        try:
            title_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], title_font_size)
        except:
            title_font = pygame.font.Font(None, title_font_size)
        
        title_text = title_font.render("分辨率设置", True, COLOR_SELECT_TEXT)
        title_rect = title_text.get_rect(center=(screen_center_x, screen_center_y - int(base_height * 0.25)))
        self.screen.blit(title_text, title_rect)
        
        # 全屏切换
        hint_font_size = int(base_height * 0.035)
        try:
            hint_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], hint_font_size)
        except:
            hint_font = pygame.font.Font(None, hint_font_size)
        
        mode_text = "当前模式：全屏" if self.is_fullscreen else "当前模式：窗口化"
        mode_surface = hint_font.render(mode_text, True, COLOR_SELECT_TEXT)
        mode_rect = mode_surface.get_rect(center=(screen_center_x, screen_center_y - int(base_height * 0.15)))
        self.screen.blit(mode_surface, mode_rect)
        
        button_text = "切换到窗口化" if self.is_fullscreen else "切换到全屏"
        self.draw_button(button_text, screen_center_x, screen_center_y - int(base_height * 0.07), "toggle_fullscreen")
        
        # 分辨率选择
        res_title = hint_font.render("分辨率选择", True, COLOR_SELECT_TEXT)
        res_title_rect = res_title.get_rect(center=(screen_center_x, screen_center_y + int(base_height * 0.08)))
        self.screen.blit(res_title, res_title_rect)
        
        button_width = int(base_height * 0.22)
        button_height = int(base_height * 0.07)
        spacing = int(base_height * 0.03)
        total_width = button_width * len(RESOLUTIONS) + spacing * (len(RESOLUTIONS) - 1)
        start_x = screen_center_x - total_width // 2 + button_width // 2
        
        for i, (w, h) in enumerate(RESOLUTIONS):
            res_text = f"{w}×{h}"
            is_active = (i == self.current_resolution_index)
            x = start_x + i * (button_width + spacing)
            self.draw_button(res_text, x, screen_center_y + int(base_height * 0.16), f"res_{i}", width=button_width, height=button_height, is_active=is_active)
        
        pygame.display.flip()

    def draw_key_settings(self):
        self.screen.fill(COLOR_BACKGROUND)
        self.buttons.clear()
        self.key_setting_buttons.clear()
        screen_center_x = self.screen_width // 2
        screen_center_y = self.screen_height // 2
        base_height = self.screen_height
        
        back_button_width = int(base_height * 0.15)
        back_button_height = int(base_height * 0.07)
        back_center_x = 30 + back_button_width // 2
        back_center_y = 30 + back_button_height // 2
        self.draw_button("← 返回", back_center_x, back_center_y, 
                        "back_to_settings", width=back_button_width, height=back_button_height)
        
        title_font_size = int(base_height * 0.08)
        try:
            title_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], title_font_size)
        except:
            title_font = pygame.font.Font(None, title_font_size)
        
        title_text = title_font.render("按键设置", True, COLOR_SELECT_TEXT)
        title_rect = title_text.get_rect(center=(screen_center_x, screen_center_y - int(base_height * 0.3)))
        self.screen.blit(title_text, title_rect)
        
        # P1-P4方块布局
        square_size = int(base_height * 0.18)
        icon_size = int(base_height * 0.1)
        spacing = int(base_height * 0.08)
        total_width = square_size * 4 + spacing * 3
        start_x = screen_center_x - total_width // 2 + square_size // 2
        start_y = screen_center_y
        
        info_font_size = int(base_height * 0.04)
        try:
            info_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], info_font_size)
        except:
            info_font = pygame.font.Font(None, info_font_size)
        
        # 检查是否已有玩家使用鼠标
        has_mouse_user = OP_TYPE_MOUSE in self.player_op_config
        
        for i in range(4):
            x = start_x + i * (square_size + spacing)
            p = self.battle_participants[i]
            is_ai = p["role"] != "玩家" or p["color_index"] == -1
            current_op = self.player_op_config[i]
            
            # 绘制玩家大方块
            square_rect = pygame.Rect(0, 0, square_size, square_size)
            square_rect.center = (x, start_y)
            square_color = ALL_COLORS[p["color_index"]] if p["color_index"] != -1 else COLOR_TRANSPARENT_BG
            if is_ai:
                square_color = tuple(c * 0.5 for c in square_color)
            pygame.draw.rect(self.screen, square_color, square_rect, border_radius=12)
            pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, square_rect, 3, border_radius=12)
            
            # 玩家编号
            p_text = info_font.render(f"P{i+1}", True, COLOR_WIN_TEXT if not is_ai else COLOR_DISABLED)
            p_rect = p_text.get_rect(center=(x, start_y - square_size//2 + int(base_height * 0.04)))
            self.screen.blit(p_text, p_rect)
            
            # 角色状态
            status_text = "AI控制" if is_ai else "玩家"
            status_surface = info_font.render(status_text, True, COLOR_WIN_TEXT if not is_ai else COLOR_DISABLED)
            status_rect = status_surface.get_rect(center=(x, start_y + square_size//2 - int(base_height * 0.04)))
            self.screen.blit(status_surface, status_rect)
            
            # 绘制操作图标按钮
            icon_y = start_y + square_size//2 + int(base_height * 0.08)
            disabled = is_ai or (current_op != OP_TYPE_MOUSE and has_mouse_user)
            self.draw_icon_button(current_op, x, icon_y, icon_size, f"op_{i}", disabled=disabled)
            
            # 操作说明
            desc_text = {
                OP_TYPE_MOUSE: "鼠标点击",
                OP_TYPE_KEY1: "WASD+空格",
                OP_TYPE_KEY2: "8456+小键盘+",
                OP_TYPE_KEY3: "IJKL+O+手柄"
            }[current_op]
            desc_surface = info_font.render(desc_text, True, COLOR_SELECT_TEXT if not is_ai else COLOR_DISABLED)
            desc_rect = desc_surface.get_rect(center=(x, icon_y + icon_size//2 + int(base_height * 0.03)))
            self.screen.blit(desc_surface, desc_rect)
        
        # 操作说明
        hint_font_size = int(base_height * 0.03)
        try:
            hint_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], hint_font_size)
        except:
            hint_font = pygame.font.Font(None, hint_font_size)
        hint_text = "点击图标切换操作方式，鼠标操作仅可分配给1名玩家，AI玩家不可修改"
        hint_surface = hint_font.render(hint_text, True, (100, 100, 100))
        hint_rect = hint_surface.get_rect(center=(screen_center_x, screen_center_y + int(base_height * 0.35)))
        self.screen.blit(hint_surface, hint_rect)
        
        pygame.display.flip()

    def draw_sound_settings(self):
        """绘制音效设置界面"""
        self.screen.fill(COLOR_BACKGROUND)
        self.buttons.clear()
        screen_center_x = self.screen_width // 2
        screen_center_y = self.screen_height // 2
        base_height = self.screen_height
        mouse_pos = pygame.mouse.get_pos()
        
        # 1. 返回按钮
        back_button_width = int(base_height * 0.15)
        back_button_height = int(base_height * 0.07)
        back_center_x = 30 + back_button_width // 2
        back_center_y = 30 + back_button_height // 2
        self.draw_button("← 返回", back_center_x, back_center_y, 
                        "back_to_settings", width=back_button_width, height=back_button_height)
        
        # 2. 标题
        title_font_size = int(base_height * 0.08)
        try:
            title_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], title_font_size)
        except:
            title_font = pygame.font.Font(None, title_font_size)
        title_text = title_font.render("音效设置", True, COLOR_SELECT_TEXT)
        title_rect = title_text.get_rect(center=(screen_center_x, screen_center_y - int(base_height * 0.25)))
        self.screen.blit(title_text, title_rect)
        
        # 3. 音量滑条
        slider_label_font_size = int(base_height * 0.045)
        try:
            slider_label_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], slider_label_font_size)
        except:
            slider_label_font = pygame.font.Font(None, slider_label_font_size)
        
        slider_width = int(base_height * 0.5)
        slider_height = int(base_height * 0.04)
        slider_x = screen_center_x - slider_width // 2
        slider_y = screen_center_y
        
        # 标签
        label_text = slider_label_font.render("音效音量", True, COLOR_SELECT_TEXT)
        label_rect = label_text.get_rect(center=(screen_center_x, slider_y - int(base_height * 0.06)))
        self.screen.blit(label_text, label_rect)
        
        # 滑条背景
        slider_bg_rect = pygame.Rect(slider_x, slider_y, slider_width, slider_height)
        pygame.draw.rect(self.screen, (200, 200, 200), slider_bg_rect, border_radius=8)
        
        # 滑条填充
        fill_width = self.sfx_volume * slider_width
        slider_fill_rect = pygame.Rect(slider_x, slider_y, fill_width, slider_height)
        pygame.draw.rect(self.screen, (100, 180, 255), slider_fill_rect, border_radius=8)
        
        # 边框
        pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, slider_bg_rect, 2, border_radius=8)
        
        # 滑块手柄
        handle_x = slider_x + fill_width
        handle_radius = slider_height // 2 + 6
        pygame.draw.circle(self.screen, (255, 255, 255), (int(handle_x), slider_y + slider_height//2), handle_radius)
        pygame.draw.circle(self.screen, COLOR_BUTTON_BORDER, (int(handle_x), slider_y + slider_height//2), handle_radius, 2)
        
        # 保存滑条区域用于交互
        self.sound_slider_rect = slider_bg_rect
        
        # 4. 音量百分比显示
        percent_text = slider_label_font.render(f"{int(self.sfx_volume * 100)}%", True, COLOR_SELECT_TEXT)
        percent_rect = percent_text.get_rect(center=(screen_center_x, slider_y + slider_height + int(base_height * 0.05)))
        self.screen.blit(percent_text, percent_rect)
        
        pygame.display.flip()

    def draw_color_settings(self):
        """绘制颜色自定义设置界面"""
        self.screen.fill(COLOR_BACKGROUND)
        self.buttons.clear()
        screen_width = self.screen_width
        screen_height = self.screen_height
        base_height = screen_height
        mouse_pos = pygame.mouse.get_pos()
        
        # 1. 左上角返回按钮
        back_button_width = int(base_height * 0.15)
        back_button_height = int(base_height * 0.07)
        back_center_x = 30 + back_button_width // 2
        back_center_y = 30 + back_button_height // 2
        self.draw_button("← 返回", back_center_x, back_center_y, 
                        "back_to_battle_setup", width=back_button_width, height=back_button_height)
        
        # 2. 顶部标题
        title_font_size = int(base_height * 0.05)
        try:
            title_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], title_font_size)
        except:
            title_font = pygame.font.Font(None, title_font_size)
        title_text = title_font.render("为角色设置自定义颜色", True, COLOR_SELECT_TEXT)
        title_rect = title_text.get_rect(center=(screen_width//2, back_center_y))
        self.screen.blit(title_text, title_rect)
        
        # 3. 顶部角色选择栏（12个颜色方块，对应12个可配置角色）
        player_square_size = int(base_height * 0.08)
        player_square_spacing = int(base_height * 0.015)
        total_player_width = player_square_size * 12 + player_square_spacing * 11
        player_start_x = (screen_width - total_player_width) // 2 + player_square_size // 2
        player_bar_y = int(base_height * 0.15)
        
        self.color_player_buttons = {}  # 存储角色选择按钮的点击区域
        for i in range(12):
            x = player_start_x + i * (player_square_size + player_square_spacing)
            y = player_bar_y
            square_rect = pygame.Rect(0, 0, player_square_size, player_square_size)
            square_rect.center = (x, y)
            
            # 绘制颜色方块
            current_color = ALL_COLORS[i]
            is_selected = (i == self.current_edit_color_index)
            border_width = int(base_height * 0.006) if is_selected else int(base_height * 0.003)
            border_color = (255,255,255) if is_selected else COLOR_BUTTON_BORDER
            
            pygame.draw.rect(self.screen, current_color, square_rect, border_radius=8)
            pygame.draw.rect(self.screen, border_color, square_rect, border_width, border_radius=8)
            
            # 绘制角色编号
            num_font_size = int(player_square_size * 0.4)
            try:
                num_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], num_font_size)
            except:
                num_font = pygame.font.Font(None, num_font_size)
            num_text = num_font.render(str(i+1), True, (255,255,255))
            num_rect = num_text.get_rect(center=(x, y))
            self.screen.blit(num_text, num_rect)
            
            # 保存按钮信息，用于点击检测
            self.color_player_buttons[f"color_player_{i}"] = {"rect": square_rect, "index": i}
        
        # 4. 核心调色盘区域配置
        picker_width = int(screen_width * 0.55)
        picker_height = int(base_height * 0.5)
        picker_x = int(screen_width * 0.05)
        picker_y = int(base_height * 0.22)
        self.color_picker_rect = pygame.Rect(picker_x, picker_y, picker_width, picker_height)
        
        # 获取当前编辑颜色的HSV值
        current_rgb = ALL_COLORS[self.current_edit_color_index]
        current_color = pygame.Color(current_rgb[0], current_rgb[1], current_rgb[2])
        h, s, v = current_color.hsva[:3]  # h:0-360, s/v:0-100
        s_normalized = s / 100
        v_normalized = v / 100
        
        # 4.1 绘制饱和度-亮度调色盘（带性能缓存，仅色相变化时重绘）
        if abs(h - self.cached_picker_hue) > 0.1 or self.cached_picker_surface is None or self.cached_picker_surface.get_size() != (picker_width, picker_height):
            picker_surface = pygame.Surface((picker_width, picker_height))
            # 逐像素绘制渐变
            for x in range(picker_width):
                for y in range(picker_height):
                    pixel_s = x / picker_width
                    pixel_v = 1 - (y / picker_height)
                    pixel_color = pygame.Color(0,0,0)
                    pixel_color.hsva = (h, pixel_s * 100, pixel_v * 100, 100)
                    picker_surface.set_at((x, y), pixel_color)
            self.cached_picker_surface = picker_surface
            self.cached_picker_hue = h
        else:
            picker_surface = self.cached_picker_surface
        
        self.screen.blit(picker_surface, (picker_x, picker_y))
        pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, self.color_picker_rect, 2)  # 边框
        
        # 4.2 绘制选色光标圆圈
        picker_cursor_x = picker_x + s_normalized * picker_width
        picker_cursor_y = picker_y + (1 - v_normalized) * picker_height
        pygame.draw.circle(self.screen, (255,255,255), (picker_cursor_x, picker_cursor_y), int(base_height * 0.018), 3)
        pygame.draw.circle(self.screen, (0,0,0), (picker_cursor_x, picker_cursor_y), int(base_height * 0.022), 2)
        
        # 5. 右侧色相条
        hue_slider_width = int(screen_width * 0.06)
        hue_slider_height = picker_height
        hue_slider_x = picker_x + picker_width + int(screen_width * 0.03)
        hue_slider_y = picker_y
        self.hue_slider_rect = pygame.Rect(hue_slider_x, hue_slider_y, hue_slider_width, hue_slider_height)
        
        # 绘制色相渐变
        hue_surface = pygame.Surface((hue_slider_width, hue_slider_height))
        for y in range(hue_slider_height):
            h_pixel = 360 * (y / hue_slider_height)
            pixel_color = pygame.Color(0,0,0)
            pixel_color.hsva = (h_pixel, 100, 100, 100)
            pygame.draw.line(hue_surface, pixel_color, (0, y), (hue_slider_width, y), 1)
        self.screen.blit(hue_surface, (hue_slider_x, hue_slider_y))
        pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, self.hue_slider_rect, 2)
        
        # 绘制色相选择滑块
        hue_cursor_y = hue_slider_y + (h / 360) * hue_slider_height
        pygame.draw.rect(self.screen, (255,255,255), 
                        pygame.Rect(hue_slider_x - 5, hue_cursor_y - 8, hue_slider_width + 10, 16), 3)
        pygame.draw.rect(self.screen, (0,0,0), 
                        pygame.Rect(hue_slider_x - 7, hue_cursor_y - 10, hue_slider_width + 14, 20), 2)
        
        # 6. 下方RGB滑块区域
        slider_area_y = picker_y + picker_height + int(base_height * 0.05)
        slider_width = int(screen_width * 0.6)
        slider_height = int(base_height * 0.04)
        slider_spacing = int(base_height * 0.06)
        label_font_size = int(base_height * 0.035)
        try:
            label_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], label_font_size)
        except:
            label_font = pygame.font.Font(None, label_font_size)
        
        r, g, b = current_rgb
        # R通道滑块
        r_label_text = label_font.render("R:", True, COLOR_SELECT_TEXT)
        r_label_rect = r_label_text.get_rect(topleft=(picker_x, slider_area_y))
        self.screen.blit(r_label_text, r_label_rect)
        
        self.r_slider_rect = pygame.Rect(picker_x + 40, slider_area_y, slider_width, slider_height)
        pygame.draw.rect(self.screen, (200,200,200), self.r_slider_rect, border_radius=4)
        r_fill_width = (r / 255) * slider_width
        pygame.draw.rect(self.screen, (220,50,50), pygame.Rect(picker_x + 40, slider_area_y, r_fill_width, slider_height), border_radius=4)
        # 滑块手柄
        r_handle_x = picker_x + 40 + r_fill_width
        pygame.draw.circle(self.screen, (255,255,255), (r_handle_x, slider_area_y + slider_height//2), slider_height//2 + 4, 2)
        # 数值显示
        r_value_text = label_font.render(f"{r}", True, COLOR_SELECT_TEXT)
        r_value_rect = r_value_text.get_rect(topleft=(picker_x + 40 + slider_width + 20, slider_area_y))
        self.screen.blit(r_value_text, r_value_rect)
        
        # G通道滑块
        g_slider_y = slider_area_y + slider_spacing
        g_label_text = label_font.render("G:", True, COLOR_SELECT_TEXT)
        g_label_rect = g_label_text.get_rect(topleft=(picker_x, g_slider_y))
        self.screen.blit(g_label_text, g_label_rect)
        
        self.g_slider_rect = pygame.Rect(picker_x + 40, g_slider_y, slider_width, slider_height)
        pygame.draw.rect(self.screen, (200,200,200), self.g_slider_rect, border_radius=4)
        g_fill_width = (g / 255) * slider_width
        pygame.draw.rect(self.screen, (50,220,50), pygame.Rect(picker_x + 40, g_slider_y, g_fill_width, slider_height), border_radius=4)
        g_handle_x = picker_x + 40 + g_fill_width
        pygame.draw.circle(self.screen, (255,255,255), (g_handle_x, g_slider_y + slider_height//2), slider_height//2 + 4, 2)
        g_value_text = label_font.render(f"{g}", True, COLOR_SELECT_TEXT)
        g_value_rect = g_value_text.get_rect(topleft=(picker_x + 40 + slider_width + 20, g_slider_y))
        self.screen.blit(g_value_text, g_value_rect)
        
        # B通道滑块
        b_slider_y = g_slider_y + slider_spacing
        b_label_text = label_font.render("B:", True, COLOR_SELECT_TEXT)
        b_label_rect = b_label_text.get_rect(topleft=(picker_x, b_slider_y))
        self.screen.blit(b_label_text, b_label_rect)
        
        self.b_slider_rect = pygame.Rect(picker_x + 40, b_slider_y, slider_width, slider_height)
        pygame.draw.rect(self.screen, (200,200,200), self.b_slider_rect, border_radius=4)
        b_fill_width = (b / 255) * slider_width
        pygame.draw.rect(self.screen, (50,50,220), pygame.Rect(picker_x + 40, b_slider_y, b_fill_width, slider_height), border_radius=4)
        b_handle_x = picker_x + 40 + b_fill_width
        pygame.draw.circle(self.screen, (255,255,255), (b_handle_x, b_slider_y + slider_height//2), slider_height//2 + 4, 2)
        b_value_text = label_font.render(f"{b}", True, COLOR_SELECT_TEXT)
        b_value_rect = b_value_text.get_rect(topleft=(picker_x + 40 + slider_width + 20, b_slider_y))
        self.screen.blit(b_value_text, b_value_rect)
        
        # 7. 底部颜色预览 + 十六进制代码
        preview_y = b_slider_y + slider_spacing
        preview_width = int(screen_width * 0.2)
        preview_height = int(base_height * 0.08)
        preview_rect = pygame.Rect(picker_x, preview_y, preview_width, preview_height)
        # 预览色块
        pygame.draw.rect(self.screen, current_rgb, preview_rect, border_radius=8)
        pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, preview_rect, 2, border_radius=8)
        
        # 十六进制色值
        hex_text = f"#{r:02X}{g:02X}{b:02X}"
        hex_font_size = int(base_height * 0.05)
        try:
            hex_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], hex_font_size)
        except:
            hex_font = pygame.font.Font(None, hex_font_size)
        hex_surface = hex_font.render(hex_text, True, COLOR_SELECT_TEXT)
        hex_rect = hex_surface.get_rect(midleft=(picker_x + preview_width + 30, preview_y + preview_height//2))
        self.screen.blit(hex_surface, hex_rect)
        
        pygame.display.flip()

    def draw_map_editor(self):
        """绘制自定义地图编辑器界面"""
        self.screen.fill(COLOR_BACKGROUND)
        self.buttons.clear()
        screen_width = self.screen_width
        screen_height = self.screen_height
        base_height = screen_height
        mouse_pos = pygame.mouse.get_pos()
        
        # 1. 左侧画布区域（“白布”），适配面板折叠状态
        if self.editor_panel_collapsed:
            canvas_width = screen_width  # 折叠时画布占满全屏
        else:
            canvas_width = int(screen_width * 0.75)  # 展开时留右侧面板空间
        canvas_height = screen_height
        canvas_rect = pygame.Rect(0, 0, canvas_width, canvas_height)
        pygame.draw.rect(self.screen, (255, 255, 255), canvas_rect)
        self.editor_canvas_rect = canvas_rect
        
        # 2. 左上角齿轮按钮（位置不变）
        gear_size = int(base_height * 0.08)
        gear_center_x = 30 + gear_size // 2
        gear_center_y = 30 + gear_size // 2
        gear_rect = pygame.Rect(0, 0, gear_size, gear_size)
        gear_rect.center = (gear_center_x, gear_center_y)
        
        is_gear_hovered = gear_rect.collidepoint(mouse_pos)
        gear_bg = COLOR_BUTTON_HOVER if is_gear_hovered else COLOR_BUTTON_BG
        pygame.draw.rect(self.screen, gear_bg, gear_rect, border_radius=8)
        pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, gear_rect, 2, border_radius=8)
        # 绘制齿轮图标（简化版）
        pygame.draw.circle(self.screen, COLOR_SELECT_TEXT, (gear_center_x, gear_center_y), int(gear_size * 0.25))
        for i in range(6):
            angle = math.pi * 2 * i / 6
            tooth_x = gear_center_x + math.cos(angle) * gear_size * 0.35
            tooth_y = gear_center_y + math.sin(angle) * gear_size * 0.35
            pygame.draw.circle(self.screen, COLOR_SELECT_TEXT, (int(tooth_x), int(tooth_y)), int(gear_size * 0.08))
        self.buttons["editor_gear"] = {"rect": gear_rect, "disabled": False}

        # ========== 新增：折叠/展开按钮 ==========
        if not self.editor_panel_collapsed:
            # 展开状态：在面板顶部显示【向右箭头】折叠按钮
            panel_x = canvas_width + 20
            collapse_btn_size = int(base_height * 0.06)
            collapse_btn_rect = pygame.Rect(panel_x, 30, collapse_btn_size, collapse_btn_size)
            is_collapse_hovered = collapse_btn_rect.collidepoint(mouse_pos)
            btn_bg = COLOR_BUTTON_HOVER if is_collapse_hovered else COLOR_BUTTON_BG
            pygame.draw.rect(self.screen, btn_bg, collapse_btn_rect, border_radius=6)
            pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, collapse_btn_rect, 2, border_radius=6)
            # 绘制向右箭头
            arrow_center = collapse_btn_rect.center
            pygame.draw.polygon(self.screen, COLOR_SELECT_TEXT, [
                (arrow_center[0] - 8, arrow_center[1] - 12),
                (arrow_center[0] + 8, arrow_center[1]),
                (arrow_center[0] - 8, arrow_center[1] + 12)
            ])
            self.buttons["editor_collapse_panel"] = {"rect": collapse_btn_rect, "disabled": False}
        else:
            # 折叠状态：在右上角显示【向左箭头】展开按钮
            expand_btn_size = int(base_height * 0.06)
            expand_btn_rect = pygame.Rect(screen_width - expand_btn_size - 20, 30, expand_btn_size, expand_btn_size)
            is_expand_hovered = expand_btn_rect.collidepoint(mouse_pos)
            btn_bg = COLOR_BUTTON_HOVER if is_expand_hovered else COLOR_BUTTON_BG
            pygame.draw.rect(self.screen, btn_bg, expand_btn_rect, border_radius=6)
            pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, expand_btn_rect, 2, border_radius=6)
            # 绘制向左箭头
            arrow_center = expand_btn_rect.center
            pygame.draw.polygon(self.screen, COLOR_SELECT_TEXT, [
                (arrow_center[0] + 8, arrow_center[1] - 12),
                (arrow_center[0] - 8, arrow_center[1]),
                (arrow_center[0] + 8, arrow_center[1] + 12)
            ])
            self.buttons["editor_expand_panel"] = {"rect": expand_btn_rect, "disabled": False}
        # ==========================================
        
        # 3. 绘制已放置的道路
        for road_data in self.editor_placed_roads:
            c1, c2 = road_data
            x1 = c1["x"] * (canvas_width / BASE_WIDTH)
            y1 = c1["y"] * (canvas_height / BASE_HEIGHT)
            x2 = c2["x"] * (canvas_width / BASE_WIDTH)
            y2 = c2["y"] * (canvas_height / BASE_HEIGHT)
            pygame.draw.line(self.screen, COLOR_ROAD, (x1, y1), (x2, y2), 16)
            pygame.draw.line(self.screen, (150,150,150), (x1, y1), (x2, y2), 2)
        
        # 4. 绘制已放置的城堡
        for castle_data in self.editor_placed_castles:
            x = castle_data["x"] * (canvas_width / BASE_WIDTH)
            y = castle_data["y"] * (canvas_height / BASE_HEIGHT)
            color = castle_data["color"]
            army = castle_data.get("army", 8)
            
            # 绘制城堡（根据是否堡垒选择形状）
            size = 40 + 40 * (min(army, 20) / 20)
            if castle_data.get("is_fortress", False):
                points = get_octagon_points(x, y, size)
            else:
                points = get_hexagon_points(x, y, size)
            pygame.draw.polygon(self.screen, color, points)
            pygame.draw.polygon(self.screen, (0,0,0), points, 3)
            
            # 如果是大城堡，绘制内部圆
            if castle_data.get("is_large", False):
                inner_radius = size * 0.4
                pygame.draw.circle(self.screen, (255,255,255), (int(x), int(y)), int(inner_radius), max(1, int(3)))
            
            # ================== 新增：在画布城堡上绘制队伍数字 ==================
            team_num = castle_data.get("team", 0)
            is_neutral = castle_data.get("is_neutral", True)
            if not is_neutral and team_num != 0:
                num_font_size = int(size * 0.5)
                try:
                    num_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], num_font_size)
                except:
                    num_font = pygame.font.Font(None, num_font_size)
                num_text = num_font.render(str(team_num), True, (255, 255, 255))
                num_rect = num_text.get_rect(center=(x, y))
                self.screen.blit(num_text, num_rect)
            # =====================================================================
            
            # 高亮选中的城堡
            if self.editor_selected_castle == castle_data:
                pygame.draw.circle(self.screen, (255,255,0), (int(x), int(y)), int(size * 1.2), 4)
        
        # 5. 右侧工具栏区域（仅展开状态显示）
        if not self.editor_panel_collapsed:
            panel_x = canvas_width + 20
            panel_y = 50 + int(base_height * 0.08)  # 给折叠按钮留出空间
            item_size = int(base_height * 0.12)
            spacing = int(base_height * 0.03)
            
            # 初始化可用玩家颜色列表（去重）
            if not self.editor_available_player_indices:
                used_colors = set()
                player_indices = []
                for p in self.battle_participants:
                    if p["color_index"] != -1:
                        c = ALL_COLORS[p["color_index"]]
                        if c not in used_colors:
                            used_colors.add(c)
                            player_indices.append(p["color_index"])
                self.editor_available_player_indices = player_indices
            
            # 如果玩家颜色列表为空，设置默认值（防止后续错误）
            if not self.editor_available_player_indices:
                self.editor_available_player_indices = [0]  # 默认使用颜色0
            
            # 确保选中的索引有效
            if self.editor_selected_normal_player_idx >= len(self.editor_available_player_indices):
                self.editor_selected_normal_player_idx = 0
            if self.editor_selected_fortress_player_idx >= len(self.editor_available_player_indices):
                self.editor_selected_fortress_player_idx = 0
            if self.editor_selected_large_player_idx >= len(self.editor_available_player_indices):
                self.editor_selected_large_player_idx = 0
            
            # 定义列数及列标题
            col_width = item_size + spacing
            normal_col_x = panel_x
            cols = [("普通城堡", normal_col_x)]
            if self.game_mode == "扩展":
                fortress_col_x = panel_x + col_width
                large_col_x = panel_x + 2 * col_width
                cols.append(("堡垒城堡", fortress_col_x))
                cols.append(("大城堡", large_col_x))
            
            # 绘制列标题
            title_font_size = int(base_height * 0.04)
            try:
                title_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], title_font_size)
            except:
                title_font = pygame.font.Font(None, title_font_size)
            for title, col_x in cols:
                title_surf = title_font.render(title, True, COLOR_SELECT_TEXT)
                self.screen.blit(title_surf, (col_x, panel_y - 30))
            
            # ----- 普通列 -----
            # 中立
            item_y0 = panel_y
            item_rect0 = pygame.Rect(normal_col_x, item_y0, item_size, item_size)
            is_selected0 = (self.editor_selected_type == "normal_neutral")
            is_hovered0 = item_rect0.collidepoint(mouse_pos)
            bg_color0 = (220,220,255) if is_selected0 else (240,240,240)
            if is_hovered0:
                bg_color0 = tuple(min(255, c+20) for c in bg_color0)
            pygame.draw.rect(self.screen, bg_color0, item_rect0, border_radius=8)
            pygame.draw.rect(self.screen, (0,0,0), item_rect0, 3 if is_selected0 else 1, border_radius=8)
            preview_x0 = normal_col_x + item_size // 2
            preview_y0 = item_y0 + item_size // 2
            preview_size = item_size * 0.35
            preview_points0 = get_hexagon_points(preview_x0, preview_y0, preview_size)
            pygame.draw.polygon(self.screen, COLOR_NEUTRAL, preview_points0)
            pygame.draw.polygon(self.screen, (0,0,0), preview_points0, 2)
            self.buttons["editor_item_normal_neutral"] = {"rect": item_rect0, "type": "normal_neutral"}
            
            # 玩家
            item_y1 = panel_y + item_size + spacing
            item_rect1 = pygame.Rect(normal_col_x, item_y1, item_size, item_size)
            normal_player_idx = self.editor_available_player_indices[self.editor_selected_normal_player_idx]
            normal_player_color = ALL_COLORS[normal_player_idx]
            is_selected1 = (self.editor_selected_type == "normal_player")
            is_hovered1 = item_rect1.collidepoint(mouse_pos)
            bg_color1 = (220,220,255) if is_selected1 else (240,240,240)
            if is_hovered1:
                bg_color1 = tuple(min(255, c+20) for c in bg_color1)
            pygame.draw.rect(self.screen, bg_color1, item_rect1, border_radius=8)
            pygame.draw.rect(self.screen, (0,0,0), item_rect1, 3 if is_selected1 else 1, border_radius=8)
            preview_x1 = normal_col_x + item_size // 2
            preview_y1 = item_y1 + item_size // 2
            preview_points1 = get_hexagon_points(preview_x1, preview_y1, preview_size)
            pygame.draw.polygon(self.screen, normal_player_color, preview_points1)
            pygame.draw.polygon(self.screen, (0,0,0), preview_points1, 2)
            # 队伍数字
            team_num1 = 0
            for p in self.battle_participants:
                if p["color_index"] == normal_player_idx:
                    team_num1 = p["team"]
                    break
            if team_num1 != 0:
                num_font_size = int(preview_size * 0.8)
                try:
                    num_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], num_font_size)
                except:
                    num_font = pygame.font.Font(None, num_font_size)
                num_text = num_font.render(str(team_num1), True, (255, 255, 255))
                num_rect = num_text.get_rect(center=(preview_x1, preview_y1))
                self.screen.blit(num_text, num_rect)
            self.buttons["editor_item_normal_player"] = {"rect": item_rect1, "type": "normal_player"}
            
            # ----- 堡垒列（仅扩展模式） -----
            if self.game_mode == "扩展":
                # 堡垒中立
                item_y0_f = panel_y
                item_rect0_f = pygame.Rect(fortress_col_x, item_y0_f, item_size, item_size)
                is_selected0_f = (self.editor_selected_type == "fortress_neutral")
                is_hovered0_f = item_rect0_f.collidepoint(mouse_pos)
                bg_color0_f = (220,220,255) if is_selected0_f else (240,240,240)
                if is_hovered0_f:
                    bg_color0_f = tuple(min(255, c+20) for c in bg_color0_f)
                pygame.draw.rect(self.screen, bg_color0_f, item_rect0_f, border_radius=8)
                pygame.draw.rect(self.screen, (0,0,0), item_rect0_f, 3 if is_selected0_f else 1, border_radius=8)
                preview_x0_f = fortress_col_x + item_size // 2
                preview_y0_f = item_y0_f + item_size // 2
                preview_points0_f = get_octagon_points(preview_x0_f, preview_y0_f, preview_size)
                pygame.draw.polygon(self.screen, COLOR_NEUTRAL, preview_points0_f)
                pygame.draw.polygon(self.screen, (0,0,0), preview_points0_f, 2)
                self.buttons["editor_item_fortress_neutral"] = {"rect": item_rect0_f, "type": "fortress_neutral"}
                
                # 堡垒玩家
                item_y1_f = panel_y + item_size + spacing
                item_rect1_f = pygame.Rect(fortress_col_x, item_y1_f, item_size, item_size)
                fortress_player_idx = self.editor_available_player_indices[self.editor_selected_fortress_player_idx]
                fortress_player_color = ALL_COLORS[fortress_player_idx]
                is_selected1_f = (self.editor_selected_type == "fortress_player")
                is_hovered1_f = item_rect1_f.collidepoint(mouse_pos)
                bg_color1_f = (220,220,255) if is_selected1_f else (240,240,240)
                if is_hovered1_f:
                    bg_color1_f = tuple(min(255, c+20) for c in bg_color1_f)
                pygame.draw.rect(self.screen, bg_color1_f, item_rect1_f, border_radius=8)
                pygame.draw.rect(self.screen, (0,0,0), item_rect1_f, 3 if is_selected1_f else 1, border_radius=8)
                preview_x1_f = fortress_col_x + item_size // 2
                preview_y1_f = item_y1_f + item_size // 2
                preview_points1_f = get_octagon_points(preview_x1_f, preview_y1_f, preview_size)
                pygame.draw.polygon(self.screen, fortress_player_color, preview_points1_f)
                pygame.draw.polygon(self.screen, (0,0,0), preview_points1_f, 2)
                # 队伍数字
                team_num1_f = 0
                for p in self.battle_participants:
                    if p["color_index"] == fortress_player_idx:
                        team_num1_f = p["team"]
                        break
                if team_num1_f != 0:
                    num_font_size = int(preview_size * 0.8)
                    try:
                        num_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], num_font_size)
                    except:
                        num_font = pygame.font.Font(None, num_font_size)
                    num_text = num_font.render(str(team_num1_f), True, (255, 255, 255))
                    num_rect = num_text.get_rect(center=(preview_x1_f, preview_y1_f))
                    self.screen.blit(num_text, num_rect)
                self.buttons["editor_item_fortress_player"] = {"rect": item_rect1_f, "type": "fortress_player"}
                
                # ----- 大城堡列 -----
                # 大中立
                item_y0_l = panel_y
                item_rect0_l = pygame.Rect(large_col_x, item_y0_l, item_size, item_size)
                is_selected0_l = (self.editor_selected_type == "large_neutral")
                is_hovered0_l = item_rect0_l.collidepoint(mouse_pos)
                bg_color0_l = (220,220,255) if is_selected0_l else (240,240,240)
                if is_hovered0_l:
                    bg_color0_l = tuple(min(255, c+20) for c in bg_color0_l)
                pygame.draw.rect(self.screen, bg_color0_l, item_rect0_l, border_radius=8)
                pygame.draw.rect(self.screen, (0,0,0), item_rect0_l, 3 if is_selected0_l else 1, border_radius=8)
                preview_x0_l = large_col_x + item_size // 2
                preview_y0_l = item_y0_l + item_size // 2
                preview_points0_l = get_hexagon_points(preview_x0_l, preview_y0_l, preview_size)
                pygame.draw.polygon(self.screen, COLOR_NEUTRAL, preview_points0_l)
                pygame.draw.polygon(self.screen, (0,0,0), preview_points0_l, 2)
                # 内部小圆
                inner_radius = preview_size * 0.4
                pygame.draw.circle(self.screen, (255,255,255), (int(preview_x0_l), int(preview_y0_l)), int(inner_radius), 2)
                self.buttons["editor_item_large_neutral"] = {"rect": item_rect0_l, "type": "large_neutral"}
                
                # 大玩家
                item_y1_l = panel_y + item_size + spacing
                item_rect1_l = pygame.Rect(large_col_x, item_y1_l, item_size, item_size)
                large_player_idx = self.editor_available_player_indices[self.editor_selected_large_player_idx]
                large_player_color = ALL_COLORS[large_player_idx]
                is_selected1_l = (self.editor_selected_type == "large_player")
                is_hovered1_l = item_rect1_l.collidepoint(mouse_pos)
                bg_color1_l = (220,220,255) if is_selected1_l else (240,240,240)
                if is_hovered1_l:
                    bg_color1_l = tuple(min(255, c+20) for c in bg_color1_l)
                pygame.draw.rect(self.screen, bg_color1_l, item_rect1_l, border_radius=8)
                pygame.draw.rect(self.screen, (0,0,0), item_rect1_l, 3 if is_selected1_l else 1, border_radius=8)
                preview_x1_l = large_col_x + item_size // 2
                preview_y1_l = item_y1_l + item_size // 2
                preview_points1_l = get_hexagon_points(preview_x1_l, preview_y1_l, preview_size)
                pygame.draw.polygon(self.screen, large_player_color, preview_points1_l)
                pygame.draw.polygon(self.screen, (0,0,0), preview_points1_l, 2)
                # 内部小圆
                inner_radius = preview_size * 0.4
                pygame.draw.circle(self.screen, (255,255,255), (int(preview_x1_l), int(preview_y1_l)), int(inner_radius), 2)
                # 队伍数字
                team_num1_l = 0
                for p in self.battle_participants:
                    if p["color_index"] == large_player_idx:
                        team_num1_l = p["team"]
                        break
                if team_num1_l != 0:
                    num_font_size = int(preview_size * 0.8)
                    try:
                        num_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], num_font_size)
                    except:
                        num_font = pygame.font.Font(None, num_font_size)
                    num_text = num_font.render(str(team_num1_l), True, (255, 255, 255))
                    num_rect = num_text.get_rect(center=(preview_x1_l, preview_y1_l))
                    self.screen.blit(num_text, num_rect)
                self.buttons["editor_item_large_player"] = {"rect": item_rect1_l, "type": "large_player"}
        
        # 6. 绘制弹出菜单（如果显示）
        if self.editor_show_menu:
            # 半透明遮罩
            overlay = pygame.Surface((screen_width, screen_height))
            overlay.set_alpha(128)
            overlay.fill((0,0,0))
            self.screen.blit(overlay, (0,0))
            
            # 菜单面板
            menu_width = int(base_height * 0.35)
            menu_height = int(base_height * 0.5)
            menu_x = (screen_width - menu_width) // 2
            menu_y = (screen_height - menu_height) // 2
            menu_rect = pygame.Rect(menu_x, menu_y, menu_width, menu_height)
            pygame.draw.rect(self.screen, COLOR_BACKGROUND, menu_rect, border_radius=12)
            pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, menu_rect, 3, border_radius=12)
            
            # 菜单按钮
            btn_width = int(menu_width * 0.8)
            btn_height = int(base_height * 0.07)
            btn_spacing = int(base_height * 0.02)
            start_y = menu_y + int(base_height * 0.08)
            
            self.draw_button("保存地图", screen_width//2, start_y, "editor_save", width=btn_width, height=btn_height)
            self.draw_button("导入地图", screen_width//2, start_y + (btn_height + btn_spacing), "editor_load", width=btn_width, height=btn_height)
            self.draw_button("开始游戏", screen_width//2, start_y + 2*(btn_height + btn_spacing), "editor_start", width=btn_width, height=btn_height)
            self.draw_button("退出", screen_width//2, start_y + 3*(btn_height + btn_spacing), "editor_exit", width=btn_width, height=btn_height)
        
        pygame.display.flip()

    def draw_pause_button(self):
        pause_text = self.default_font.render("暂停", True, COLOR_SELECT_TEXT)
        map_right_x = self.offset_x + BASE_WIDTH * self.scale
        map_top_y = self.offset_y
        pause_rect = pause_text.get_rect(topright=(map_right_x - 10, map_top_y + 10))
        bg_rect = pause_rect.inflate(20, 10)
        mouse_pos = pygame.mouse.get_pos()
        is_hovered = bg_rect.collidepoint(mouse_pos)
        bg_color = COLOR_BUTTON_HOVER if is_hovered else COLOR_BUTTON_BG
        pygame.draw.rect(self.screen, bg_color, bg_rect, border_radius=4)
        pygame.draw.rect(self.screen, COLOR_BUTTON_BORDER, bg_rect, 2, border_radius=4)
        self.screen.blit(pause_text, pause_rect)
        self.buttons["pause"] = {"rect": bg_rect, "disabled": False}

    def draw_pause_menu(self):
        overlay = pygame.Surface((self.screen_width, self.screen_height))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        self.buttons.clear()
        screen_center_x = self.screen_width // 2
        screen_center_y = self.screen_height // 2
        base_height = self.screen_height
        
        title_font_size = int(base_height * 0.08)
        try:
            title_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], title_font_size)
        except:
            title_font = pygame.font.Font(None, title_font_size)
        
        pause_title = title_font.render("游戏暂停", True, COLOR_WIN_TEXT)
        pause_rect = pause_title.get_rect(center=(screen_center_x, screen_center_y - int(base_height * 0.2)))
        pygame.draw.rect(self.screen, (0, 0, 0), pause_rect.inflate(20, 10), border_radius=8)
        self.screen.blit(pause_title, pause_rect)
        
        button_spacing = int(base_height * 0.12)
        self.draw_button("继续", screen_center_x, screen_center_y - button_spacing//2, "resume")
        self.draw_button("重新开始", screen_center_x, screen_center_y + button_spacing//2, "restart")
        self.draw_button("退出", screen_center_x, screen_center_y + button_spacing * 1.5, "quit")
        
        pygame.display.flip()

    def handle_keyboard_input(self, event):
        if self.game_over or self.game_state != GAME_STATE_PLAY:
            return
        
        for op_type, key_map in OP_KEY_MAPPING.items():
            # 1. 查找该操作类型对应的玩家
            player = None
            player_idx = -1
            for i in range(4):
                if (self.player_op_config[i] == op_type and 
                    self.battle_participants[i]["role"] == "玩家" and 
                    self.battle_participants[i]["color_index"] != -1):
                    player = {"color": ALL_COLORS[self.battle_participants[i]["color_index"]], "index": i}
                    player_idx = i
                    break
            if not player:
                continue
            
            state = self.keyboard_input_states[op_type]
            player_roads = self.get_player_roads(player["color"])
            

            
            # 3. 发送士兵键（优化冷却逻辑，彻底避免重复触发）
            if event.key == key_map["send"]:
                current_time = pygame.time.get_ticks()
                # 冷却延长到300ms，覆盖硬件连击、系统延迟等所有边缘场景
                if current_time - state["last_send_time"] < 300:
                    return
                # 【关键】只要按了出兵键就立即更新冷却时间，不管后续能不能出兵，彻底锁死重复触发
                state["last_send_time"] = current_time

                if not player_roads:
                    return
                if state["selected_road_idx"] >= len(player_roads):
                    state["selected_road_idx"] = len(player_roads) - 1
                
                selected_road = player_roads[state["selected_road_idx"]]
                castle1 = selected_road.castle1
                castle2 = selected_road.castle2
                start_castle = None
                target_castle = None
                
                player_side = selected_road.get_player_castle_side(player["color"])
                if player_side != -1:
                    start_castle = castle1 if player_side == 0 else castle2
                    target_castle = castle2 if player_side == 0 else castle1
                else:
                    # 同色道路根据光标位置自动选起点，和鼠标逻辑一致
                    cursor_x = state["cursor_x"]
                    cursor_y = state["cursor_y"]
                    dist1 = math.hypot(cursor_x - castle1.base_x, cursor_y - castle1.base_y)
                    dist2 = math.hypot(cursor_x - castle2.base_x, cursor_y - castle2.base_y)
                    start_castle = castle1 if dist1 < dist2 else castle2
                    target_castle = castle2 if dist1 < dist2 else castle1
                
                if start_castle and start_castle.army >= 2:
                    send_army = start_castle.army // 2
                    start_castle.army -= send_army
                    self.soldiers.append(Soldier(
                        start_castle, target_castle, send_army, 
                        start_castle.color, self.scale, self.offset_x, self.offset_y, 
                        team=start_castle.team
                    ))
            
            # 3. 切换出兵方向键（保留原有逻辑）
            if event.key == key_map["switch_dir1"] or event.key == key_map["switch_dir2"]:
                if not player_roads:
                    return
                if state["selected_road_idx"] >= len(player_roads):
                    state["selected_road_idx"] = len(player_roads) - 1
                current_road = player_roads[state["selected_road_idx"]]
                
                player_side = current_road.get_player_castle_side(player["color"])
                if player_side == -1:
                    state["selected_direction"] = 1 - state["selected_direction"]
            
            # 4. 发送士兵键（保留原有出兵逻辑，但使用光标选中的道路）
            if event.key == key_map["send"]:
                if not player_roads:
                    return
                if state["selected_road_idx"] >= len(player_roads):
                    state["selected_road_idx"] = len(player_roads) - 1
                
                selected_road = player_roads[state["selected_road_idx"]]
                castle1 = selected_road.castle1
                castle2 = selected_road.castle2
                start_castle = None
                target_castle = None
                
                player_side = selected_road.get_player_castle_side(player["color"])
                if player_side != -1:
                    start_castle = castle1 if player_side == 0 else castle2
                    target_castle = castle2 if player_side == 0 else castle1
                else:
                    start_castle = castle1 if state["selected_direction"] == 0 else castle2
                    target_castle = castle2 if state["selected_direction"] == 0 else castle1
                
                if start_castle and start_castle.army >= 2:
                    send_army = start_castle.army // 2
                    start_castle.army -= send_army
                    self.soldiers.append(Soldier(
                        start_castle, target_castle, send_army, 
                        start_castle.color, self.scale, self.offset_x, self.offset_y, 
                        team=start_castle.team
                    ))

    def update_virtual_cursors(self):
        """每帧更新键盘虚拟光标位置，支持长按连续移动"""
        if self.game_over or self.game_state != GAME_STATE_PLAY:
            return
        
        pressed_keys = pygame.key.get_pressed()
        for op_type, key_map in OP_KEY_MAPPING.items():
            # 查找该操作类型对应的活跃玩家
            player = None
            for i in range(4):
                if (self.player_op_config[i] == op_type and 
                    self.battle_participants[i]["role"] == "玩家" and 
                    self.battle_participants[i]["color_index"] != -1):
                    player = {"color": ALL_COLORS[self.battle_participants[i]["color_index"]]}
                    break
            if not player:
                continue
            
            state = self.keyboard_input_states[op_type]
            player_roads = self.get_player_roads(player["color"])
            moved = False
            
            # 检测方向键持续按下，每帧更新位置
            if pressed_keys[key_map["up"]]:
                state["cursor_y"] = max(0, state["cursor_y"] - VIRTUAL_CURSOR_SPEED)
                moved = True
            if pressed_keys[key_map["down"]]:
                state["cursor_y"] = min(BASE_HEIGHT, state["cursor_y"] + VIRTUAL_CURSOR_SPEED)
                moved = True
            if pressed_keys[key_map["left"]]:
                state["cursor_x"] = max(0, state["cursor_x"] - VIRTUAL_CURSOR_SPEED)
                moved = True
            if pressed_keys[key_map["right"]]:
                state["cursor_x"] = min(BASE_WIDTH, state["cursor_x"] + VIRTUAL_CURSOR_SPEED)
                moved = True
            
            # 移动后更新选中的道路
            if moved and player_roads:
                cursor_screen_x = state["cursor_x"] * self.scale + self.offset_x
                cursor_screen_y = state["cursor_y"] * self.scale + self.offset_y
                found_idx = -1
                for idx, road in enumerate(player_roads):
                    if road.is_clicked((cursor_screen_x, cursor_screen_y), self.scale, self.offset_x, self.offset_y):
                        found_idx = idx
                        break
                if found_idx != -1:
                    state["selected_road_idx"] = found_idx

    def handle_joystick_input(self):
        """
        优化后：仅处理摇杆移动，按键事件统一放到主循环处理
        避免内部调用 pygame.event.get() 清空事件队列
        """
        if self.game_over or self.game_state != GAME_STATE_PLAY:
            return
        
        current_time = pygame.time.get_ticks()
        op_type = OP_TYPE_KEY3
        
        # 1. 校验当前OP_TYPE_KEY3是否有活跃玩家
        player = None
        player_color = None
        for i in range(4):
            if (self.player_op_config[i] == op_type and 
                self.battle_participants[i]["role"] == "玩家" and 
                self.battle_participants[i]["color_index"] != -1):
                player = self.battle_participants[i]
                player_color = ALL_COLORS[player["color_index"]]
                break
        if not player or not self.joysticks:
            return
        
        # 获取手柄和光标状态
        joystick = self.joysticks[0]
        cursor_state = self.keyboard_input_states[op_type]
        player_roads = self.get_player_roads(player_color)
        
        # 2. 摇杆直接控制光标（保留之前优化的流畅逻辑）
        if current_time - cursor_state["last_input_time"] >= JOYSTICK_INPUT_COOLDOWN:
            axis_x = joystick.get_axis(JOYSTICK_AXIS_X)
            axis_y = joystick.get_axis(JOYSTICK_AXIS_Y)
            moved = False
            
            if abs(axis_x) > JOYSTICK_DEADZONE or abs(axis_y) > JOYSTICK_DEADZONE:
                # 线性变速：推动幅度越大，移动速度越快
                stick_magnitude = math.hypot(axis_x, axis_y)
                stick_magnitude = min(stick_magnitude, 1.0)
                move_speed = JOYSTICK_CURSOR_MIN_SPEED + stick_magnitude * (JOYSTICK_CURSOR_MAX_SPEED - JOYSTICK_CURSOR_MIN_SPEED)
                
                # 直接修改光标坐标
                if abs(axis_x) > JOYSTICK_DEADZONE:
                    cursor_state["cursor_x"] += axis_x * move_speed
                    cursor_state["cursor_x"] = max(0, min(BASE_WIDTH, cursor_state["cursor_x"]))
                    moved = True
                if abs(axis_y) > JOYSTICK_DEADZONE:
                    cursor_state["cursor_y"] += axis_y * move_speed
                    cursor_state["cursor_y"] = max(0, min(BASE_HEIGHT, cursor_state["cursor_y"]))
                    moved = True
            
            # 移动后更新选中的道路
            if moved and player_roads:
                cursor_state["last_input_time"] = current_time
                cursor_screen_x = cursor_state["cursor_x"] * self.scale + self.offset_x
                cursor_screen_y = cursor_state["cursor_y"] * self.scale + self.offset_y
                found_road_idx = -1
                for idx, road in enumerate(player_roads):
                    if road.is_clicked((cursor_screen_x, cursor_screen_y), self.scale, self.offset_x, self.offset_y):
                        found_road_idx = idx
                        break
                if found_road_idx != -1:
                    cursor_state["selected_road_idx"] = found_road_idx
        
        # 【关键移除】删除内部的 pygame.event.get() 调用，避免清空事件队列

    def get_ai_difficulty(self, ai_color):
        for p in self.battle_participants:
            if p["color_index"] == -1:
                continue
            if ALL_COLORS[p["color_index"]] == ai_color and p["role"] != "玩家":
                return p["role"]
        return "简单"
    
    def _simple_ai_act(self):
        current_time = pygame.time.get_ticks()
        # 遍历所有简单难度AI的颜色
        for p in self.battle_participants:
            if p["color_index"] == -1 or p["role"] != "简单":
                continue
            color = ALL_COLORS[p["color_index"]]
            # 统计当前颜色占领的城堡数
            own_castles = [c for c in self.castles if c.color == color and not c.is_neutral]
            own_castle_count = len(own_castles)
            # 确定执行间隔：≤4个城堡3秒，＞4个城堡1.5秒
            interval = DIFFICULTY_INTERVALS["简单"] if own_castle_count <=4 else SIMPLE_AI_INTERVAL_AFTER_4_CASTLES
            # 检查是否到执行时间
            if current_time - self.simple_ai_last_act_time.get(color, 0) < interval:
                continue
            # 随机选一个自己的城堡
            if not own_castles:
                self.simple_ai_last_act_time[color] = current_time
                continue
            random_castle = random.choice(own_castles)
            # 随机选一条该城堡的路
            castle_roads = [r for r in self.roads if r.castle1 == random_castle or r.castle2 == random_castle]
            if not castle_roads:
                self.simple_ai_last_act_time[color] = current_time
                continue
            random_road = random.choice(castle_roads)
            # 确定出兵的目标城堡
            target_castle = random_road.castle2 if random_road.castle1 == random_castle else random_road.castle1
            # 执行出兵（复用原出兵逻辑）
            self._send_ai_soldier(random_castle, target_castle)
            # 更新上次执行时间
            self.simple_ai_last_act_time[color] = current_time

    # ====================== 【修改】AI逻辑：同队视为己方 ======================
    def update_ai(self):
        if self.game_over or self.game_state != GAME_STATE_PLAY:
            return
        
        # 【修改1】调用新的简单AI逻辑（放在最前面优先执行）
        self._simple_ai_act()
        
        current_time = pygame.time.get_ticks()
        all_ai_castles = []
        for c in self.castles:
            if c.is_neutral:
                continue
            is_ai = True
            for p in self.battle_participants:
                if p["color_index"] != -1 and ALL_COLORS[p["color_index"]] == c.color and p["role"] == "玩家":
                    is_ai = False
                    break
            if is_ai:
                all_ai_castles.append(c)


        
        # 中等难度AI
        medium_ai_castles = [c for c in all_ai_castles if self.get_ai_difficulty(c.color) == "中等"]
        if current_time - self.last_medium_back_castle_check >= BACK_CASTLE_CHECK_INTERVAL:
            for ai_castle in medium_ai_castles:
                if ai_castle.army < 2:
                    continue
                # 获取AI的队伍
                ai_team = ai_castle.team
                castle_info = self._classify_ai_castle(ai_castle, ai_team)
                castle_type = castle_info["base_type"]
                self_army = ai_castle.army

                if castle_type == "后方":
                    # 【修改1】重做困难AI后方逻辑
                    # 友方目标：同队（同色+同色队友），先过滤目标兵力>17的
                    all_allies = castle_info["same_color"] + castle_info["same_team"]
                    all_valid_targets = [c for c in all_allies if c.army <= 17]
                    if not all_valid_targets:
                        continue
                    
                    # 选所有符合条件的友方里兵力最小的
                    min_army_target = min(all_valid_targets, key=lambda c: c.army)
                    self_army = ai_castle.army
                    
                    # 确定出兵概率
                    if self_army <= 4:
                        send_probability = 0.3  # 兵力≤4→30%
                    else:
                        send_probability = 0.6  # 兵力>4→60%
                        # 冗余检查（防止意外情况）
                        if min_army_target.army > 17:
                            send_probability = 0.0
                    
                    # 概率判定
                    if random.random() >= send_probability:
                        continue
                    
                    # 存入队列（保留原有优先级和就绪时间）
                    priority = CASTLE_PRIORITY[castle_type]
                    self.hard_ai_pending_queues[ai_castle.color].append(
                        (ai_castle, min_army_target, priority, current_time)
                    )
            self.last_medium_back_castle_check = current_time

        if current_time - self.last_medium_ai_check >= DIFFICULTY_INTERVALS["中等"]:
            for ai_castle in medium_ai_castles:
                if ai_castle.army < 2:
                    continue
                ai_team = ai_castle.team
                castle_info = self._classify_ai_castle(ai_castle, ai_team)
                castle_type = castle_info["base_type"]
                self_army = ai_castle.army

                if castle_type == "扩张":
                    # ========== 新增：兵力满时随机派兵 ==========
                    if ai_castle.army >= ai_castle.max_army:
                        if random.random() < 0.5:  # 50%概率
                            # 随机选择一条路
                            if castle_info["connected_roads"]:
                                road = random.choice(castle_info["connected_roads"])
                                # 确定目标城堡
                                target = road.castle2 if road.castle1 == ai_castle else road.castle1
                                priority = CASTLE_PRIORITY[castle_type]
                                self.medium_ai_pending_queues[ai_castle.color].append(
                                    (ai_castle, target, priority, current_time)
                                )
                                continue  # 执行后跳过后续逻辑
                    # ===========================================
                    
                    # 原有逻辑：向较弱中立城堡出兵
                    valid_neutral = [c for c in castle_info["neutral"] if c.army < self_army / 2]
                    if not valid_neutral:
                        continue
                    if random.random() >= 0.5:
                        continue
                    target_castle = random.choice(valid_neutral)
                    priority = CASTLE_PRIORITY[castle_type]
                    self.medium_ai_pending_queues[ai_castle.color].append(
                        (ai_castle, target_castle, priority, current_time)
                    )

                elif castle_type == "前线":
                    send_probability = 0.0
                    valid_targets = []
                    if self_army > 17:
                        if random.random() < 0.7:
                            if random.random() < 0.5:
                                if castle_info["enemy"]:
                                    valid_targets = castle_info["enemy"]
                                    send_probability = 1.0
                            else:
                                if castle_info["neutral"]:
                                    valid_targets = castle_info["neutral"]
                                    send_probability = 1.0
                    elif len(castle_info["enemy"]) > 0 and len(castle_info["neutral"]) > 0:
                        enemy_valid = all(c.army < self_army / 2 for c in castle_info["enemy"])
                        neutral_valid = all(c.army < self_army / 2 for c in castle_info["neutral"])
                        if enemy_valid and neutral_valid:
                            valid_targets = castle_info["enemy"] + castle_info["neutral"]
                            send_probability = 0.6
                    if not valid_targets:
                        valid_enemy = [c for c in castle_info["enemy"] if c.army < self_army / 2]
                        if valid_enemy:
                            valid_targets = valid_enemy
                            send_probability = 0.7
                    if not valid_targets:
                        valid_neutral = [c for c in castle_info["neutral"] if c.army < self_army / 4]
                        if valid_neutral:
                            valid_targets = valid_neutral
                            send_probability = 0.7

                    if not valid_targets:
                        continue
                    if random.random() >= send_probability:
                        continue
                    target_castle = random.choice(valid_targets)
                    priority = CASTLE_PRIORITY[castle_type]
                    self.medium_ai_pending_queues[ai_castle.color].append(
                        (ai_castle, target_castle, priority, current_time)
                    )
            self.last_medium_ai_check = current_time

        # 中等AI执行出兵
        for ai_color in list(self.medium_ai_pending_queues.keys()):
            queue = self.medium_ai_pending_queues[ai_color]
            if not queue:
                continue
            last_action_time = self.medium_ai_last_action_time.get(ai_color, 0)
            if current_time - last_action_time < MEDIUM_AI_ACTION_INTERVAL:
                continue
            sorted_queue = sorted(queue, key=lambda x: (-x[2], x[3]))
            ai_castle, target_castle, _, ready_time = sorted_queue[0]
            if current_time - ready_time < MEDIUM_AI_ACTION_INTERVAL:
                continue
            if ai_castle.army >= 2:
                if self._send_ai_soldier(ai_castle, target_castle):
                    to_remove = None
                    for item in queue:
                        if item[0] == ai_castle and item[1] == target_castle:
                            to_remove = item
                            break
                    if to_remove:
                        queue.remove(to_remove)
                    self.medium_ai_last_action_time[ai_color] = current_time

        # 困难难度AI
        hard_ai_castles = [c for c in all_ai_castles if self.get_ai_difficulty(c.color) == "困难"]
        if current_time - self.last_hard_back_castle_check >= BACK_CASTLE_CHECK_INTERVAL:
            for ai_castle in hard_ai_castles:
                if ai_castle.army < 2:
                    continue
                ai_team = ai_castle.team
                castle_info = self._classify_ai_castle(ai_castle, ai_team)
                castle_type = castle_info["base_type"]

                if castle_type == "后方":
                    # 同队城堡都可以作为目标，过滤兵力>18的
                    all_allies = castle_info["same_color"] + castle_info["same_team"]
                    
                    # ================== 【修改点 1】 后方优先支援前线/扩张城堡 ==================
                    # 第一步：筛选出同队中属于"前线"或"扩张"类型的城堡
                    front_expand_allies = []
                    for ally in all_allies:
                        # 重新分类这个友方城堡，看它是不是在前线或在扩张
                        ally_info = self._classify_ai_castle(ally, ai_castle.team)
                        if ally_info["type"] in ["前线", "扩张"] and ally.army <= 18:
                            front_expand_allies.append(ally)
                    
                    target_castle = None
                    if front_expand_allies:
                        # 优先选择前线/扩张中兵力最少的
                        target_castle = min(front_expand_allies, key=lambda c: c.army)
                    else:
                        # 如果没有前线/扩张需要支援，再选所有同队中兵力最少的
                        same_color_valid = [c for c in castle_info["same_color"] if c.army <= 18]
                        same_team_valid = [c for c in castle_info["same_team"] if c.army <= 18]
                        all_valid = same_color_valid + same_team_valid
                        if not all_valid:
                            continue
                        target_castle = min(all_valid, key=lambda c: c.army)
                    # =========================================================================
                    
                    self_army = ai_castle.army
                    send_probability = 0.2 if self_army <= 4 else 0.6
                    if random.random() >= send_probability:
                        continue
                    
                    priority = CASTLE_PRIORITY[castle_type]
                    self.hard_ai_pending_queues[ai_castle.color].append(
                        (ai_castle, target_castle, priority, current_time) # 这里变量名改成 target_castle
                    )
            self.last_hard_back_castle_check = current_time

        if current_time - self.last_hard_ai_check >= DIFFICULTY_INTERVALS["困难"]:
            for ai_castle in hard_ai_castles:
                if ai_castle.army < 2:
                    continue
                ai_team = ai_castle.team
                castle_info = self._classify_ai_castle(ai_castle, ai_team)
                castle_type = castle_info["base_type"]
                self_army = ai_castle.army

                if castle_type == "扩张":
                    # ========== 新增：兵力满时随机向中立城堡出兵 ==========
                    if ai_castle.army >= ai_castle.max_army:
                        if random.random() < 0.5:  # 50%概率
                            # 找出所有连接中立城堡的道路
                            neutral_roads = []
                            for road in castle_info["connected_roads"]:
                                other = road.castle2 if road.castle1 == ai_castle else road.castle1
                                if other.is_neutral:
                                    neutral_roads.append((road, other))
                            if neutral_roads:
                                road, target = random.choice(neutral_roads)
                                priority = CASTLE_PRIORITY[castle_type]
                                self.hard_ai_pending_queues[ai_castle.color].append(
                                    (ai_castle, target, priority, current_time)
                                )
                                continue  # 执行后跳过后续逻辑
                    # ===================================================
                    
                    target_found = False
                    for neutral_castle in castle_info["neutral"]:
                        neutral_connected_roads = [r for r in self.roads if r.castle1 == neutral_castle or r.castle2 == neutral_castle]
                        has_other_color = False
                        for road in neutral_connected_roads:
                            other = road.castle2 if road.castle1 == neutral_castle else road.castle1
                            if other == ai_castle:
                                continue
                            # 检查是否是敌方（非同队）
                            if not other.is_neutral and (other.team == 0 or other.team != ai_team):
                                has_other_color = True
                                break
                        
                        if not has_other_color:
                            if self_army > neutral_castle.army:
                                if random.random() < 0.6:
                                    priority = CASTLE_PRIORITY[castle_type]
                                    self.hard_ai_pending_queues[ai_castle.color].append(
                                        (ai_castle, neutral_castle, priority, current_time)
                                    )
                                    target_found = True
                                    break
                        elif has_other_color:
                            valid_neutral = [c for c in castle_info["neutral"] if c.army < self_army / 2]
                            if valid_neutral:
                                if random.random() < 0.5:
                                    target_castle = random.choice(valid_neutral)
                                    priority = CASTLE_PRIORITY[castle_type]
                                    self.hard_ai_pending_queues[ai_castle.color].append(
                                        (ai_castle, target_castle, priority, current_time)
                                    )
                                    target_found = True
                                    break

                elif castle_type == "前线":
                    send_probability = 0.0
                    valid_targets = []
                    if self_army >= MAX_ARMY:
                        if random.random() < 0.7:
                            if random.random() < 0.5:
                                if castle_info["enemy"]:
                                    valid_targets = castle_info["enemy"]
                                    send_probability = 1.0
                            else:
                                if castle_info["neutral"]:
                                    valid_targets = castle_info["neutral"]
                                    send_probability = 1.0
                    elif len(castle_info["enemy"]) > 0 and len(castle_info["neutral"]) > 0:
                        enemy_valid = all(c.army < self_army / 2 for c in castle_info["enemy"])
                        neutral_valid = all(c.army < self_army / 2 for c in castle_info["neutral"])
                        if enemy_valid and neutral_valid:
                            valid_targets = castle_info["enemy"] + castle_info["neutral"]
                            send_probability = 0.6
                    if not valid_targets:
                        valid_enemy = [c for c in castle_info["enemy"] if c.army < self_army / 2]
                        if valid_enemy:
                            valid_targets = valid_enemy
                            send_probability = 0.7
                    if not valid_targets:
                        valid_neutral = [c for c in castle_info["neutral"] if c.army < self_army / 4]
                        if valid_neutral:
                            valid_targets = valid_neutral
                            send_probability = 0.7

                    if not valid_targets:
                        continue
                    if random.random() >= send_probability:
                        continue
                    target_castle = random.choice(valid_targets)
                    priority = CASTLE_PRIORITY[castle_type]
                    
                    # ================== 【修改点 2 优化版】 智能检查待执行命令 ==================
                    current_queue = self.hard_ai_pending_queues[ai_castle.color]
                    has_pending = False
                    # 检查是否已有命令
                    for i, item in enumerate(current_queue):
                        if item[0] == ai_castle:
                            # 发现已有一个旧命令
                            old_priority = item[2]
                            new_priority = CASTLE_PRIORITY[castle_type]
                            
                            # 如果新命令优先级更高 (3 > 2 或 3 > 1)，则删除旧命令，允许添加新命令
                            if new_priority > old_priority:
                                del current_queue[i]
                                break # 跳出循环，允许添加新命令
                            else:
                                # 旧命令优先级相同或更高，不添加新命令
                                has_pending = True
                                break
                                
                    if has_pending:
                        continue
                    # ==============================================================================
                    
                    self.hard_ai_pending_queues[ai_castle.color].append(
                        (ai_castle, target_castle, priority, current_time)
                    )
            self.last_hard_ai_check = current_time

        # 困难AI执行出兵
        # ================== 【修改点 3】 困难AI按优先级执行出兵 ==================
        # ================== 【核心重写】困难AI执行逻辑：即时扫描 + 优先级抢占 ==================
        for ai_color in list(self.hard_ai_pending_queues.keys()):
            queue = self.hard_ai_pending_queues[ai_color]
            last_action_time = self.hard_ai_last_action_time.get(ai_color, 0)
            
            # 1. 检查全局冷却时间
            if current_time - last_action_time < HARD_AI_ACTION_INTERVAL:
                continue

            # 获取该AI当前的所有城堡
            current_ai_castles = [c for c in self.castles if c.color == ai_color and not c.is_neutral]
            if not current_ai_castles:
                continue

            # 获取该AI的队伍编号
            ai_team = current_ai_castles[0].team if current_ai_castles else 0

            action_taken = False
            
            # -------------------------------------------------------------------------
            # 【最高优先级】即时扫描：现在有没有前线城堡兵力溢出(>17)？
            # 这是最高指令，直接无视队列里的旧命令，立即发兵
            # -------------------------------------------------------------------------
            if not action_taken:
                for castle in current_ai_castles:
                    if action_taken: break
                    if castle.army < 18: # 兵力不满18不考虑紧急出兵
                        continue
                    
                    # 【即时分类】现在重新判定这个城堡是不是前线
                    info_now = self._classify_ai_castle(castle, ai_team)
                    if info_now["type"] != "前线":
                        continue
                    
                    # 是前线且兵多，立即找目标打
                    targets = info_now["enemy"] + info_now["neutral"]
                    if targets:
                        # 找最弱的目标
                        target = min(targets, key=lambda t: t.army)
                        # 执行出兵
                        if self._send_ai_soldier(castle, target):
                            self.hard_ai_last_action_time[ai_color] = current_time
                            action_taken = True
                            # 【重要】如果这个城堡之前在队列里有旧的支援命令，把它删掉，防止误操作
                            # 修正：deque不支持切片赋值，改用 clear + extend
                            new_queue_data = [item for item in queue if item[0] != castle]
                            queue.clear()
                            queue.extend(new_queue_data)

            # -------------------------------------------------------------------------
            # 【次高优先级】即时扫描：前线城堡有优势但没满(>8)，看看队列里有没有现成的攻击令
            # -------------------------------------------------------------------------
            if not action_taken:
                # 先清理一下队列：把那些“出发城堡已经不是自己的了”或者“类型不对”的过期命令删掉
                valid_queue = []
                for item in queue:
                    from_castle, to_castle, prio, _ = item
                    # 检查出发城堡是否还属于自己
                    if from_castle not in current_ai_castles:
                        continue
                    # 重新分类
                    info = self._classify_ai_castle(from_castle, ai_team)
                    # 只保留前线的攻击令
                    if info["type"] == "前线" and prio == 3:
                        valid_queue.append(item)
                
                if valid_queue:
                    # 按时间排序，取最早的
                    valid_queue.sort(key=lambda x: x[3])
                    ai_castle, target_castle, _, ready_time = valid_queue[0]
                    if current_time - ready_time >= 0 and ai_castle.army >= 2:
                        if self._send_ai_soldier(ai_castle, target_castle):
                            queue.remove(valid_queue[0])
                            self.hard_ai_last_action_time[ai_color] = current_time
                            action_taken = True

            # -------------------------------------------------------------------------
            # 【普通优先级】处理扩张和后方（只有在前线没事干的时候才处理）
            # -------------------------------------------------------------------------
            if not action_taken and queue:
                # 这里我们还是用队列，但优先处理扩张(2)，再处理后方(1)
                # 同时再次检查单城堡命令限制
                sorted_queue = sorted(queue, key=lambda x: (-x[2], x[3]))
                ai_castle, target_castle, _, ready_time = sorted_queue[0]
                
                # 安全检查
                if ai_castle not in current_ai_castles:
                    queue.remove(sorted_queue[0])
                    continue
                
                if current_time - ready_time >= HARD_AI_ACTION_INTERVAL and ai_castle.army >= 2:
                    # 【防止后方瞎跑】如果是后方城堡，现在检查一下：是不是突然有仗打了？
                    # 如果后方城堡突然变成前线了，取消这次支援行动，等下一轮直接攻击
                    info_now = self._classify_ai_castle(ai_castle, ai_team)
                    if info_now["type"] == "前线" and sorted_queue[0][2] == 1:
                        queue.remove(sorted_queue[0]) # 移除旧的支援令
                        continue
                    
                    if self._send_ai_soldier(ai_castle, target_castle):
                        queue.remove(sorted_queue[0])
                        self.hard_ai_last_action_time[ai_color] = current_time
                        action_taken = True
        # ======================================================================================
    # ====================== 【修改】士兵逻辑：同队士兵不碰撞，同队城堡直接加兵 ======================
    def update_soldiers(self):
        if self.game_over or self.game_state != GAME_STATE_PLAY:
            return
        
        for soldier in self.soldiers:
            soldier.update()
        
        to_remove = set()
        for i in range(len(self.soldiers)):
            if i in to_remove:
                continue
            for j in range(i + 1, len(self.soldiers)):
                if j in to_remove:
                    continue
                s1 = self.soldiers[i]
                s2 = self.soldiers[j]
                if s1.check_soldier_collision(s2, self.scale):
                    if s1.army > s2.army:
                        s1.army -= s2.army
                        to_remove.add(j)
                    elif s2.army > s1.army:
                        s2.army -= s1.army
                        to_remove.add(i)
                    else:
                        to_remove.add(i)
                        to_remove.add(j)
        
        self.soldiers = [s for idx, s in enumerate(self.soldiers) if idx not in to_remove]
        
        to_remove = []
        for soldier in self.soldiers:
            if soldier.check_collision(soldier.target, self.scale, self.offset_x, self.offset_y):
                target = soldier.target
                # 同队或同色直接加兵
                if soldier.color == target.color or (soldier.team != 0 and soldier.team == target.team):
                    target.army += soldier.army
                    target.army = min(target.army, target.max_army)
                else:
                    # ========== 堡垒防御加倍处理 ==========
                    if target.is_fortress:
                        # 每2个士兵才能消灭1个堡垒兵
                        effective_army = soldier.army // 2
                        if effective_army >= target.army:
                            # 占领堡垒
                            old_target_army = target.army
                            # 消耗的士兵数量：2 * old_target_army
                            remaining_soldiers = soldier.army - 2 * old_target_army
                            target.color = soldier.color
                            target.team = soldier.team
                            target.army = remaining_soldiers
                            target.is_neutral = False
                        else:
                            # 堡垒未被占领，减少堡垒兵力
                            target.army -= effective_army
                    else:
                        # 普通城堡，原逻辑
                        target.army -= soldier.army
                        if target.army <= 0:
                            target.color = soldier.color
                            target.team = soldier.team
                            target.army = abs(target.army)
                            target.is_neutral = False
                    # =====================================
                to_remove.append(soldier)
        
        for s in to_remove:
            if s in self.soldiers:
                self.soldiers.remove(s)

    # ====================== 【修改】胜利条件：同队视为一个整体 ======================
    def check_win_condition(self):
        if self.game_state != GAME_STATE_PLAY:
            return
        
        # 收集所有非中立城堡的队伍
        active_teams = set()
        team_colors = defaultdict(set)
        
        for castle in self.castles:
            if not castle.is_neutral:
                if castle.team != 0:
                    active_teams.add(castle.team)
                    team_colors[castle.team].add(castle.color)
                else:
                    # 无队伍的单独作为一个"队伍"
                    active_teams.add(castle.color)
        
        if len(active_teams) == 1:
            if not self.game_over: # 【新增】只在第一次判定结束时播放一次
                self._play_cached_sound("win")
            self.game_over = True
            winner = list(active_teams)[0]
            
            # 判断是队伍还是个人
            if isinstance(winner, int):
                self.win_team = winner
                # 找出该队伍中的所有玩家
                self.win_players = []
                for i in range(4):
                    p = self.battle_participants[i]
                    if p["color_index"] != -1 and p["team"] == winner and p["role"] == "玩家":
                        self.win_players.append(i + 1)  # P1-P4
            else:
                self.win_team = 0
                # 找出获胜颜色对应的玩家
                self.win_players = []
                for i in range(4):
                    p = self.battle_participants[i]
                    if p["color_index"] != -1 and ALL_COLORS[p["color_index"]] == winner and p["role"] == "玩家":
                        self.win_players.append(i + 1)

    def _draw_game_background(self):
        all_players = self.get_all_players()
        
        # 第一层：绘制所有道路底色
        for road in self.roads:
            road.draw_base(self.screen, self.scale, self.offset_x, self.offset_y)
        
        # 第二层：绘制所有玩家的普通箭头
        for player in all_players:
            player_color = player["color"]
            op_type = player["op_type"]
            state = self.keyboard_input_states.get(op_type, None)
            player_roads = self.get_player_roads(player_color)
            
            for road in player_roads:
                is_selected = False
                if state and road in player_roads:
                    road_idx = player_roads.index(road)
                    if road_idx == state["selected_road_idx"]:
                        continue
                road.draw(self.screen, self.scale, self.offset_x, self.offset_y,
                         player_color=player_color, is_selected=False)
        
        # 第二层补：绘制鼠标玩家悬停道路的高亮
        mouse_player = self.get_mouse_player()
        if mouse_player:
            mouse_color = mouse_player["color"]
            mouse_roads = self.get_player_roads(mouse_color)
            mouse_pos = pygame.mouse.get_pos()
            # 转换鼠标坐标到基础分辨率（方便计算距离）
            mouse_base_x = (mouse_pos[0] - self.offset_x) / self.scale
            mouse_base_y = (mouse_pos[1] - self.offset_y) / self.scale
            
            for road in mouse_roads:
                if road.is_clicked(mouse_pos, self.scale, self.offset_x, self.offset_y):
                    # 计算鼠标离哪个城堡近，确定高亮方向
                    dist1 = math.hypot(mouse_base_x - road.castle1.base_x, mouse_base_y - road.castle1.base_y)
                    dist2 = math.hypot(mouse_base_x - road.castle2.base_x, mouse_base_y - road.castle2.base_y)
                    selected_direction = 0 if dist1 < dist2 else 1
                    # 绘制高亮，和键盘效果一致
                    road.draw(self.screen, self.scale, self.offset_x, self.offset_y,
                             player_color=mouse_color, is_selected=True,
                             selected_direction=selected_direction,
                             highlight_color=mouse_color)
                    break  # 一次只高亮一条路

        # 第三层：绘制所有键盘玩家的选中高亮和箭头
        for player in all_players:
            player_color = player["color"]
            op_type = player["op_type"]
            state = self.keyboard_input_states.get(op_type, None)
            player_roads = self.get_player_roads(player_color)
            
            if state and player_roads:
                if state["selected_road_idx"] >= len(player_roads):
                    state["selected_road_idx"] = len(player_roads) - 1
                selected_road = player_roads[state["selected_road_idx"]]
                # 【修改】根据光标位置动态计算高亮方向，不再用固定的selected_direction
                cursor_x = state["cursor_x"]
                cursor_y = state["cursor_y"]
                dist1 = math.hypot(cursor_x - selected_road.castle1.base_x, cursor_y - selected_road.castle1.base_y)
                dist2 = math.hypot(cursor_x - selected_road.castle2.base_x, cursor_y - selected_road.castle2.base_y)
                dynamic_direction = 0 if dist1 < dist2 else 1
                
                selected_road.draw(self.screen, self.scale, self.offset_x, self.offset_y,
                                  player_color=player_color, is_selected=True,
                                  selected_direction=dynamic_direction,
                                  highlight_color=player_color)
        
        # 第四层：绘制城堡和士兵
        for castle in self.castles:
            castle.draw(self.screen, self.scale, self.offset_x, self.offset_y)
        for soldier in self.soldiers:
            soldier.draw(self.screen, self.scale, self.offset_x, self.offset_y)
        
        # 绘制胜利提示
        if self.game_over:
            win_font_size = int(self.screen_height * 0.1)
            try:
                win_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], win_font_size)
            except:
                win_font = pygame.font.Font(None, win_font_size)
            hint_font_size = int(self.screen_height * 0.04)
            try:
                hint_font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], hint_font_size)
            except:
                hint_font = pygame.font.Font(None, hint_font_size)
            
            # 【修改】生成胜利文本
            if self.win_players:
                # 有玩家获胜
                if len(self.win_players) == 1:
                    win_text = f"P{self.win_players[0]}获胜！"
                else:
                    # 多个玩家组队获胜
                    player_names = [f"P{p}" for p in self.win_players]
                    win_text = "、".join(player_names) + "获胜！"
            else:
                # AI获胜
                if self.win_team != 0:
                    win_text = f"队伍{self.win_team}获胜！"
                else:
                    win_text = "AI获胜！"
            
            text_surface = win_font.render(win_text, True, COLOR_WIN_TEXT)
            text_rect = text_surface.get_rect(center=(self.screen_width//2, self.screen_height//2))
            pygame.draw.rect(self.screen, (0,0,0), text_rect.inflate(20,20), border_radius=8)
            self.screen.blit(text_surface, text_rect)
            
            hint_text = "按 R 键重新开始"
            hint_surface = hint_font.render(hint_text, True, COLOR_WIN_TEXT)
            hint_rect = hint_surface.get_rect(center=(self.screen_width//2, self.screen_height//2 + int(self.screen_height * 0.1)))
            pygame.draw.rect(self.screen, (0,0,0), hint_rect.inflate(20,10), border_radius=4)
            self.screen.blit(hint_surface, hint_rect)
        
        # ====================== 【修改】绘制虚拟光标（和玩家颜色一致） ======================
        for op_type in [OP_TYPE_KEY1, OP_TYPE_KEY2, OP_TYPE_KEY3]:
            cursor_state = self.keyboard_input_states.get(op_type)
            if not cursor_state:
                continue
            
            # 查找该操作类型对应的活跃玩家，同时获取玩家颜色
            player_color = None
            for i in range(4):
                if (self.player_op_config[i] == op_type and 
                    self.battle_participants[i]["role"] == "玩家" and 
                    self.battle_participants[i]["color_index"] != -1):
                    player_color = ALL_COLORS[self.battle_participants[i]["color_index"]]
                    break
            # 无活跃玩家则不绘制光标
            if not player_color:
                continue
            
            # 转换基础分辨率光标到屏幕实际坐标
            cursor_screen_x = cursor_state["cursor_x"] * self.scale + self.offset_x
            cursor_screen_y = cursor_state["cursor_y"] * self.scale + self.offset_y
            
            # 绘制光标（填充色为玩家自身颜色，边框保留黑色）
            cursor_radius = int(VIRTUAL_CURSOR_SIZE * self.scale)
            pygame.draw.circle(
                self.screen, 
                player_color,  # 用玩家颜色替换固定红色
                (int(cursor_screen_x), int(cursor_screen_y)), 
                cursor_radius
            )
            pygame.draw.circle(
                self.screen, 
                VIRTUAL_CURSOR_BORDER_COLOR, 
                (int(cursor_screen_x), int(cursor_screen_y)), 
                cursor_radius, 
                max(1, int(self.scale * 2))
            )

    def draw_game(self):
        self.screen.fill(COLOR_BACKGROUND)
        if self.game_state == GAME_STATE_MODE_SELECT:
            self.draw_mode_select()
            return
        elif self.game_state == GAME_STATE_GAME_MODE_SELECT:   # 新增分支
            self.draw_game_mode_select()
            return
        elif self.game_state == GAME_STATE_BATTLE_SETUP:
            self.draw_battle_setup()
            return
        elif self.game_state == GAME_STATE_MAP_SETUP:
            self.draw_map_setup()
            return
        elif self.game_state == GAME_STATE_SETTINGS:
            self.draw_settings()
            return
        elif self.game_state == GAME_STATE_RESOLUTION_SETTINGS:
            self.draw_resolution_settings()
            return
        # ================== 【修复】新增：按键设置界面绘制分支 ==================
        elif self.game_state == GAME_STATE_KEY_SETTINGS:
            self.draw_key_settings()
            return
        # ================== 新增：音效设置界面 ==================
        elif self.game_state == GAME_STATE_SOUND_SETTINGS:
            self.draw_sound_settings()
            return
        # =========================================================================
        elif self.game_state == GAME_STATE_COLOR_SETTINGS:
            self.draw_color_settings()
            return
        # ================== 新增：地图编辑器界面 ==================
        elif self.game_state == GAME_STATE_MAP_EDITOR or self.game_state == GAME_STATE_EDITOR_MENU:
            self.draw_map_editor()
            return
        # =========================================================
        elif self.game_state == GAME_STATE_PAUSED:
            self._draw_game_background()
            self.draw_pause_menu()
            return
        self._draw_game_background()
        self.draw_pause_button()
        self._render_perf_debug()#查看帧率
        pygame.display.flip()

    # ====================== 【修改】点击事件：添加队伍选择逻辑 ======================
    def handle_click(self, mouse_pos):
        # ========== 修复：点击音效逻辑 ==========
        # 【关键】如果是游戏进行中 (PLAY)，暂时不执行通用音效检测
        # 因为游戏中主要是发兵操作，不需要 click 声，避免误触
        # ========== 新增：优先处理模式选择界面 ==========
        if self.game_state == GAME_STATE_GAME_MODE_SELECT:
            if "mode_classic" in self.buttons and not self.buttons["mode_classic"]["disabled"] and self.buttons["mode_classic"]["rect"].collidepoint(mouse_pos):
                self.game_mode = "经典"
                self.game_state = GAME_STATE_BATTLE_SETUP
                self._play_cached_sound("click")
                return
            elif "mode_expansion" in self.buttons and not self.buttons["mode_expansion"]["disabled"] and self.buttons["mode_expansion"]["rect"].collidepoint(mouse_pos):
                self.game_mode = "扩展"
                self.game_state = GAME_STATE_BATTLE_SETUP
                self._play_cached_sound("click")
                return
            elif "back_to_main" in self.buttons and not self.buttons["back_to_main"]["disabled"] and self.buttons["back_to_main"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_MODE_SELECT
                self._play_cached_sound("click")
                return
        # =================================================
        clicked_any_button = False
        if self.game_state != GAME_STATE_PLAY:
            # 只有非 PLAY 状态（菜单、设置、编辑器），才执行通用按钮检测
            for btn_info in self.buttons.values():
                if isinstance(btn_info, dict) and "rect" in btn_info and "disabled" in btn_info:
                    if not btn_info["disabled"] and btn_info["rect"].collidepoint(mouse_pos):
                        clicked_any_button = True
                        break
            # 同时也要检查颜色方块、队伍选择、按键设置等特殊按钮字典
            if not clicked_any_button and hasattr(self, "color_square_buttons"):
                for btn_info in self.color_square_buttons.values():
                    if isinstance(btn_info, dict) and "rect" in btn_info:
                        if btn_info["rect"].collidepoint(mouse_pos):
                            clicked_any_button = True
                            break
            if not clicked_any_button and hasattr(self, "team_buttons"):
                for btn_info in self.team_buttons.values():
                    if isinstance(btn_info, dict) and "rect" in btn_info:
                        if btn_info["rect"].collidepoint(mouse_pos):
                            clicked_any_button = True
                            break
            if not clicked_any_button and hasattr(self, "key_setting_buttons"):
                for btn_info in self.key_setting_buttons.values():
                    if isinstance(btn_info, dict) and "rect" in btn_info and "disabled" in btn_info:
                        if not btn_info["disabled"] and btn_info["rect"].collidepoint(mouse_pos):
                            clicked_any_button = True
                            break
            if not clicked_any_button and hasattr(self, "color_player_buttons"):
                for btn_info in self.color_player_buttons.values():
                    if isinstance(btn_info, dict) and "rect" in btn_info:
                        if btn_info["rect"].collidepoint(mouse_pos):
                            clicked_any_button = True
                            break
        
        # 只有确实点中了按钮才播放音效
        if clicked_any_button:
            self._play_cached_sound("click")
        # ===========================================
        
        current_time = pygame.time.get_ticks()
        
        # 暂停按钮
        if "pause" in self.buttons and not self.buttons["pause"]["disabled"] and self.buttons["pause"]["rect"].collidepoint(mouse_pos):
            if self.game_state == GAME_STATE_PLAY:
                self._play_cached_sound("click") # 【补充】暂停按钮也是UI，手动补一个点击声
                self.game_state = GAME_STATE_PAUSED
                return
        
        # 主菜单
        if self.game_state == GAME_STATE_MODE_SELECT:
            if "start_game" in self.buttons and not self.buttons["start_game"]["disabled"] and self.buttons["start_game"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_GAME_MODE_SELECT   # 改为模式选择界面
            elif "settings" in self.buttons and not self.buttons["settings"]["disabled"] and self.buttons["settings"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_SETTINGS
            elif "quit_game" in self.buttons and not self.buttons["quit_game"]["disabled"] and self.buttons["quit_game"]["rect"].collidepoint(mouse_pos):
                self.running = False
        
        # 战斗设置
        elif self.game_state == GAME_STATE_BATTLE_SETUP:
            if "back_to_main" in self.buttons and not self.buttons["back_to_main"]["disabled"] and self.buttons["back_to_main"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_MODE_SELECT
                return
            # 颜色设置入口按钮
            if "color_settings" in self.buttons and not self.buttons["color_settings"]["disabled"] and self.buttons["color_settings"]["rect"].collidepoint(mouse_pos):
                self.current_edit_color_index = 0
                self.cached_picker_hue = -1  # 清空缓存
                self.game_state = GAME_STATE_COLOR_SETTINGS
                return
            
            # 【新增】队伍选择
            for button_id, button_info in self.team_buttons.items():
                if button_info["rect"].collidepoint(mouse_pos):
                    idx = button_info["index"]
                    participant = self.battle_participants[idx]
                    if participant["color_index"] == -1:
                        continue
                    # 队伍编号循环：0 -> 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 0
                    participant["team"] = (participant["team"] + 1) % 7
                    return
            
            # 颜色方块选择
            for button_id, button_info in self.color_square_buttons.items():
                if button_info["rect"].collidepoint(mouse_pos):
                    idx = button_info["index"]
                    participant = self.battle_participants[idx]
                    current_color_idx = participant["color_index"]
                    
                    if current_color_idx == -1:
                        used_colors = set(p["color_index"] for p in self.battle_participants if p["color_index"] != -1)
                        for i in range(12):
                            if i not in used_colors:
                                participant["color_index"] = i
                                break
                    else:
                        used_colors = set(p["color_index"] for p in self.battle_participants if p["color_index"] != -1 and p != participant)
                        next_color_idx = current_color_idx + 1
                        found = False
                        while next_color_idx < 12:
                            if next_color_idx not in used_colors:
                                participant["color_index"] = next_color_idx
                                found = True
                                break
                            next_color_idx += 1
                        if not found:
                            participant["color_index"] = -1
                            participant["team"] = 0  # 清空队伍
                    return
            
            # 角色选择
            for button_id, button_info in self.role_buttons.items():
                if button_info["rect"].collidepoint(mouse_pos):
                    idx = button_info["index"]
                    participant = self.battle_participants[idx]
                    current_role = participant["role"]
                    
                    current_role_idx = ROLE_OPTIONS.index(current_role)
                    new_role_idx = (current_role_idx + 1) % len(ROLE_OPTIONS)
                    participant["role"] = ROLE_OPTIONS[new_role_idx]
                    return
            
            active_count = sum(1 for p in self.battle_participants if p["color_index"] != -1)
            if active_count >= 2 and "next_to_map_setup" in self.buttons and not self.buttons["next_to_map_setup"]["disabled"] and self.buttons["next_to_map_setup"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_MAP_SETUP
                return
        
        # 地图设置
        elif self.game_state == GAME_STATE_MAP_SETUP:
            if "back_to_battle_setup" in self.buttons and not self.buttons["back_to_battle_setup"]["disabled"] and self.buttons["back_to_battle_setup"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_BATTLE_SETUP
                return
            if "min_castle_sub" in self.buttons and not self.buttons["min_castle_sub"]["disabled"] and self.buttons["min_castle_sub"]["rect"].collidepoint(mouse_pos):
                if self.map_min_castle > MAP_CASTLE_ABSOLUTE_MIN:
                    self.map_min_castle -= 1
                return
            if "min_castle_add" in self.buttons and not self.buttons["min_castle_add"]["disabled"] and self.buttons["min_castle_add"]["rect"].collidepoint(mouse_pos):
                if self.map_min_castle < self.map_max_castle:
                    self.map_min_castle += 1
                return
            if "max_castle_sub" in self.buttons and not self.buttons["max_castle_sub"]["disabled"] and self.buttons["max_castle_sub"]["rect"].collidepoint(mouse_pos):
                if self.map_max_castle > self.map_min_castle:
                    self.map_max_castle -= 1
                return
            if "max_castle_add" in self.buttons and not self.buttons["max_castle_add"]["disabled"] and self.buttons["max_castle_add"]["rect"].collidepoint(mouse_pos):
                if self.map_max_castle < MAP_CASTLE_ABSOLUTE_MAX:
                    self.map_max_castle += 1
                return
            if "start_game" in self.buttons and not self.buttons["start_game"]["disabled"] and self.buttons["start_game"]["rect"].collidepoint(mouse_pos):
                self.reset_game()
                self.game_state = GAME_STATE_PLAY
                return
            # ========== 修复：打开地图编辑器，完全重置所有状态 ==========
            if "open_map_editor" in self.buttons and not self.buttons["open_map_editor"]["disabled"] and self.buttons["open_map_editor"]["rect"].collidepoint(mouse_pos):
                # 初始化编辑器（完全重置，不留旧状态）
                self.editor_placed_castles = []
                self.editor_placed_roads = []
                #self.editor_placeable_castles = [] 
                #self.editor_selected_type_idx = 0  # 【关键修复】重置选中索引
                self.editor_selected_castle = None
                self.editor_show_menu = False
                self.editor_panel_collapsed = False # 【补充】重置折叠状态
                self.game_state = GAME_STATE_MAP_EDITOR
                return
            # ========== 新增：堡垒数量增减 ==========
            if "fortress_sub" in self.buttons and not self.buttons["fortress_sub"]["disabled"] and self.buttons["fortress_sub"]["rect"].collidepoint(mouse_pos):
                if self.fortress_count > self.fortress_min:
                    self.fortress_count -= 1
                return
            if "fortress_add" in self.buttons and not self.buttons["fortress_add"]["disabled"] and self.buttons["fortress_add"]["rect"].collidepoint(mouse_pos):
                if self.fortress_count < self.fortress_max:
                    self.fortress_count += 1
                return
            if "large_sub" in self.buttons and not self.buttons["large_sub"]["disabled"] and self.buttons["large_sub"]["rect"].collidepoint(mouse_pos):
                if self.large_count > self.large_min:
                    self.large_count -= 1
                return
            if "large_add" in self.buttons and not self.buttons["large_add"]["disabled"] and self.buttons["large_add"]["rect"].collidepoint(mouse_pos):
                if self.large_count < self.large_max:
                    self.large_count += 1
                return
        
        # 主设置界面
        elif self.game_state == GAME_STATE_SETTINGS:
            if "resolution_settings" in self.buttons and not self.buttons["resolution_settings"]["disabled"] and self.buttons["resolution_settings"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_RESOLUTION_SETTINGS
            elif "key_settings" in self.buttons and not self.buttons["key_settings"]["disabled"] and self.buttons["key_settings"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_KEY_SETTINGS
            # ========== 新增：音效设置入口 ==========
            elif "sound_settings" in self.buttons and not self.buttons["sound_settings"]["disabled"] and self.buttons["sound_settings"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_SOUND_SETTINGS
            # =======================================
            elif "back_to_menu" in self.buttons and not self.buttons["back_to_menu"]["disabled"] and self.buttons["back_to_menu"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_MODE_SELECT
        
        # 分辨率设置界面
        elif self.game_state == GAME_STATE_RESOLUTION_SETTINGS:
            if "back_to_settings" in self.buttons and not self.buttons["back_to_settings"]["disabled"] and self.buttons["back_to_settings"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_SETTINGS
                return
            if "toggle_fullscreen" in self.buttons and not self.buttons["toggle_fullscreen"]["disabled"] and self.buttons["toggle_fullscreen"]["rect"].collidepoint(mouse_pos):
                self.toggle_fullscreen()
            for i in range(len(RESOLUTIONS)):
                button_id = f"res_{i}"
                if button_id in self.buttons and not self.buttons[button_id]["disabled"] and self.buttons[button_id]["rect"].collidepoint(mouse_pos):
                    self.set_resolution(i)
        
        # 按键设置界面
        elif self.game_state == GAME_STATE_KEY_SETTINGS:
            if "back_to_settings" in self.buttons and not self.buttons["back_to_settings"]["disabled"] and self.buttons["back_to_settings"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_SETTINGS
                return
            
            # 操作方式切换
            op_options = [OP_TYPE_MOUSE, OP_TYPE_KEY1, OP_TYPE_KEY2, OP_TYPE_KEY3]
            for button_id, button_info in self.key_setting_buttons.items():
                if button_info["rect"].collidepoint(mouse_pos) and not button_info["disabled"]:
                    p_idx = int(button_id.split("_")[1])
                    current_op = self.player_op_config[p_idx]
                    current_op_idx = op_options.index(current_op)
                    new_op_idx = (current_op_idx + 1) % len(op_options)
                    new_op = op_options[new_op_idx]
                    
                    # 鼠标操作唯一限制
                    has_mouse = OP_TYPE_MOUSE in self.player_op_config
                    if new_op == OP_TYPE_MOUSE and has_mouse:
                        continue
                    
                    self.player_op_config[p_idx] = new_op
                    return
        
        # 暂停菜单
        elif self.game_state == GAME_STATE_PAUSED:
            if "resume" in self.buttons and not self.buttons["resume"]["disabled"] and self.buttons["resume"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_PLAY
            elif "restart" in self.buttons and not self.buttons["restart"]["disabled"] and self.buttons["restart"]["rect"].collidepoint(mouse_pos):
                self.reset_game()
                self.game_state = GAME_STATE_PLAY
            elif "quit" in self.buttons and not self.buttons["quit"]["disabled"] and self.buttons["quit"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_MODE_SELECT
        
        # 游戏内鼠标出兵
        elif self.game_state == GAME_STATE_PLAY:
            if current_time - self.last_mouse_click_time < MOUSE_CLICK_DELAY:
                return
            
            mouse_player = self.get_mouse_player()
            if not mouse_player:
                return
            player_color = mouse_player["color"]
            
            for road in self.roads:
                if road.is_clicked(mouse_pos, self.scale, self.offset_x, self.offset_y):
                    castle1 = road.castle1
                    castle2 = road.castle2
                    start_castle = None
                    target_castle = None
                    
                    if castle1.color == player_color and castle2.color != player_color:
                        start_castle = castle1
                        target_castle = castle2
                    elif castle2.color == player_color and castle1.color != player_color:
                        start_castle = castle2
                        target_castle = castle1
                    elif castle1.color == player_color and castle2.color == player_color:
                        mx_base = (mouse_pos[0] - self.offset_x) / self.scale
                        my_base = (mouse_pos[1] - self.offset_y) / self.scale
                        dist1 = math.hypot(mx_base - castle1.base_x, my_base - castle1.base_y)
                        dist2 = math.hypot(mx_base - castle2.base_x, my_base - castle2.base_y)
                        start_castle = castle1 if dist1 < dist2 else castle2
                        target_castle = castle2 if dist1 < dist2 else castle1
                    
                    if start_castle and start_castle.army >= 2:
                        send_army = start_castle.army // 2
                        start_castle.army -= send_army
                        self.soldiers.append(Soldier(start_castle, target_castle, send_army, start_castle.color, self.scale, self.offset_x, self.offset_y, team=start_castle.team))
                        self._play_cached_sound("send") # 【新增】发兵音效
                        self.last_mouse_click_time = current_time
                        break
        # ========== 新增：颜色设置界面点击处理 ==========
        elif self.game_state == GAME_STATE_COLOR_SETTINGS:
            # 返回按钮
            if "back_to_battle_setup" in self.buttons and not self.buttons["back_to_battle_setup"]["disabled"] and self.buttons["back_to_battle_setup"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_BATTLE_SETUP
                # 重置所有拖动状态
                self.is_dragging_color_picker = False
                self.is_dragging_hue_slider = False
                self.is_dragging_r_slider = False
                self.is_dragging_g_slider = False
                self.is_dragging_b_slider = False
                return
            
            # 顶部角色选择按钮点击
            if hasattr(self, "color_player_buttons"):
                for button_id, button_info in self.color_player_buttons.items():
                    if button_info["rect"].collidepoint(mouse_pos):
                        self.current_edit_color_index = button_info["index"]
                        # 切换角色时清空缓存，强制重绘调色盘
                        self.cached_picker_hue = -1
                        return
            
            # 调色盘点击选色
            if hasattr(self, "color_picker_rect") and self.color_picker_rect.collidepoint(mouse_pos):
                self.is_dragging_color_picker = True
                # 计算饱和度和亮度
                rel_x = mouse_pos[0] - self.color_picker_rect.x
                rel_y = mouse_pos[1] - self.color_picker_rect.y
                s = max(0, min(1, rel_x / self.color_picker_rect.width))
                v = max(0, min(1, 1 - (rel_y / self.color_picker_rect.height)))
                # 获取当前色相
                current_rgb = ALL_COLORS[self.current_edit_color_index]
                current_color = pygame.Color(current_rgb[0], current_rgb[1], current_rgb[2])
                h = current_color.hsva[0]
                # 更新颜色
                new_color = pygame.Color(0,0,0)
                new_color.hsva = (h, s*100, v*100, 100)
                ALL_COLORS[self.current_edit_color_index] = (new_color.r, new_color.g, new_color.b)
                return
            
            # 色相条点击
            if hasattr(self, "hue_slider_rect") and self.hue_slider_rect.collidepoint(mouse_pos):
                self.is_dragging_hue_slider = True
                rel_y = mouse_pos[1] - self.hue_slider_rect.y
                h = max(0, min(360, 360 * (rel_y / self.hue_slider_rect.height)))
                # 同步饱和度和亮度
                current_rgb = ALL_COLORS[self.current_edit_color_index]
                current_color = pygame.Color(current_rgb[0], current_rgb[1], current_rgb[2])
                _, s, v = current_color.hsva[:3]
                # 更新颜色
                new_color = pygame.Color(0,0,0)
                new_color.hsva = (h, s, v, 100)
                ALL_COLORS[self.current_edit_color_index] = (new_color.r, new_color.g, new_color.b)
                return
            
            # R滑块点击
            if hasattr(self, "r_slider_rect") and self.r_slider_rect.collidepoint(mouse_pos):
                self.is_dragging_r_slider = True
                rel_x = max(self.r_slider_rect.left, min(self.r_slider_rect.right, mouse_pos[0])) - self.r_slider_rect.x
                r = max(0, min(255, int(255 * (rel_x / self.r_slider_rect.width))))
                current_rgb = list(ALL_COLORS[self.current_edit_color_index])
                current_rgb[0] = r
                ALL_COLORS[self.current_edit_color_index] = tuple(current_rgb)
                return
            
            # G滑块点击
            if hasattr(self, "g_slider_rect") and self.g_slider_rect.collidepoint(mouse_pos):
                self.is_dragging_g_slider = True
                rel_x = max(self.g_slider_rect.left, min(self.g_slider_rect.right, mouse_pos[0])) - self.g_slider_rect.x
                g = max(0, min(255, int(255 * (rel_x / self.g_slider_rect.width))))
                current_rgb = list(ALL_COLORS[self.current_edit_color_index])
                current_rgb[1] = g
                ALL_COLORS[self.current_edit_color_index] = tuple(current_rgb)
                return
            
            # B滑块点击
            if hasattr(self, "b_slider_rect") and self.b_slider_rect.collidepoint(mouse_pos):
                self.is_dragging_b_slider = True
                rel_x = max(self.b_slider_rect.left, min(self.b_slider_rect.right, mouse_pos[0])) - self.b_slider_rect.x
                b = max(0, min(255, int(255 * (rel_x / self.b_slider_rect.width))))
                current_rgb = list(ALL_COLORS[self.current_edit_color_index])
                current_rgb[2] = b
                ALL_COLORS[self.current_edit_color_index] = tuple(current_rgb)
                return
        # ========== 新增：自定义地图编辑器点击处理 ==========
        elif self.game_state == GAME_STATE_MAP_EDITOR or self.game_state == GAME_STATE_EDITOR_MENU:
            # 【新增】处理折叠/展开按钮
            if "editor_collapse_panel" in self.buttons and not self.buttons["editor_collapse_panel"]["disabled"] and self.buttons["editor_collapse_panel"]["rect"].collidepoint(mouse_pos):
                self.editor_panel_collapsed = True
                return
            if "editor_expand_panel" in self.buttons and not self.buttons["editor_expand_panel"]["disabled"] and self.buttons["editor_expand_panel"]["rect"].collidepoint(mouse_pos):
                self.editor_panel_collapsed = False
                return
            
            # 1. 处理弹出菜单按钮
            if self.editor_show_menu:
                if "editor_save" in self.buttons and not self.buttons["editor_save"]["disabled"] and self.buttons["editor_save"]["rect"].collidepoint(mouse_pos):
                    # 保存地图逻辑
                    try:
                        import tkinter as tk
                        from tkinter import filedialog
                        root = tk.Tk()
                        root.withdraw()
                        file_path = filedialog.asksaveasfilename(
                            defaultextension=".map",
                            filetypes=[("Castle Map Files", "*.map"), ("All Files", "*.*")],
                            title="保存地图"
                        )
                        if file_path:
                            import json
                            save_data = {
                                "version": CUSTOM_MAP_DATA_VERSION,
                                "castles": self.editor_placed_castles,
                                "roads": [] # 道路存索引对，避免循环引用
                            }
                            # 转换道路数据为索引
                            for c1, c2 in self.editor_placed_roads:
                                try:
                                    i1 = self.editor_placed_castles.index(c1)
                                    i2 = self.editor_placed_castles.index(c2)
                                    save_data["roads"].append([i1, i2])
                                except:
                                    pass
                            with open(file_path, 'w', encoding='utf-8') as f:
                                json.dump(save_data, f)
                    except Exception as e:
                        print(f"保存失败: {e}")
                    return
                
                if "editor_load" in self.buttons and not self.buttons["editor_load"]["disabled"] and self.buttons["editor_load"]["rect"].collidepoint(mouse_pos):
                    # 导入地图逻辑
                    try:
                        import tkinter as tk
                        from tkinter import filedialog
                        root = tk.Tk()
                        root.withdraw()
                        file_path = filedialog.askopenfilename(
                            filetypes=[("Castle Map Files", "*.map"), ("All Files", "*.*")],
                            title="导入地图"
                        )
                        if file_path:
                            import json
                            with open(file_path, 'r', encoding='utf-8') as f:
                                load_data = json.load(f)
                            self.editor_placed_castles = load_data.get("castles", [])
                            self.editor_placed_roads = []
                            # 重建道路
                            for i1, i2 in load_data.get("roads", []):
                                if 0 <= i1 < len(self.editor_placed_castles) and 0 <= i2 < len(self.editor_placed_castles):
                                    self.editor_placed_roads.append((self.editor_placed_castles[i1], self.editor_placed_castles[i2]))
                            self.editor_show_menu = False
                    except Exception as e:
                        print(f"导入失败: {e}")
                    return
                
                if "editor_start" in self.buttons and not self.buttons["editor_start"]["disabled"] and self.buttons["editor_start"]["rect"].collidepoint(mouse_pos):
                    # 使用自定义地图开始游戏
                    self._start_game_from_editor()
                    return
                
                if "editor_exit" in self.buttons and not self.buttons["editor_exit"]["disabled"] and self.buttons["editor_exit"]["rect"].collidepoint(mouse_pos):
                    self.game_state = GAME_STATE_MAP_SETUP
                    self.editor_show_menu = False
                    self.editor_placed_castles = []
                    self.editor_placed_roads = []
                    self.editor_placeable_castles = []
                    self.editor_selected_type_idx = 0  # 【补充】退出时也重置索引
                    self.editor_panel_collapsed = False # 【补充】退出时也重置折叠状态
                    return
                
                # 点击遮罩关闭菜单
                self.editor_show_menu = False
                return
            
            # 2. 齿轮按钮
            if "editor_gear" in self.buttons and not self.buttons["editor_gear"]["disabled"] and self.buttons["editor_gear"]["rect"].collidepoint(mouse_pos):
                self.editor_show_menu = True
                return
            
            # 3. 右侧列表选择
            for button_id, button_info in self.buttons.items():
                if button_id.startswith("editor_item_") and "rect" in button_info:
                    if button_info["rect"].collidepoint(mouse_pos):
                        item_type = button_info.get("type")  # 如 "normal_neutral", "normal_player", "fortress_neutral", "fortress_player", "large_neutral", "large_player"
                        
                        if item_type == "normal_neutral":
                            self.editor_selected_type = "normal_neutral"
                        elif item_type == "fortress_neutral":
                            self.editor_selected_type = "fortress_neutral"
                        elif item_type == "large_neutral":
                            self.editor_selected_type = "large_neutral"
                        elif item_type == "normal_player":
                            # 切换普通玩家颜色索引
                            self.editor_selected_normal_player_idx = (self.editor_selected_normal_player_idx + 1) % len(self.editor_available_player_indices)
                            self.editor_selected_type = "normal_player"
                        elif item_type == "fortress_player":
                            # 切换堡垒玩家颜色索引
                            self.editor_selected_fortress_player_idx = (self.editor_selected_fortress_player_idx + 1) % len(self.editor_available_player_indices)
                            self.editor_selected_type = "fortress_player"
                        elif item_type == "large_player":
                            # 切换大玩家颜色索引
                            self.editor_selected_large_player_idx = (self.editor_selected_large_player_idx + 1) % len(self.editor_available_player_indices)
                            self.editor_selected_type = "large_player"
                        return
            
            # 4. 画布点击
            if hasattr(self, "editor_canvas_rect") and self.editor_canvas_rect.collidepoint(mouse_pos):
                # 转换坐标到基础分辨率比例
                canvas_w = self.editor_canvas_rect.width
                canvas_h = self.editor_canvas_rect.height
                rel_x = (mouse_pos[0] - self.editor_canvas_rect.x) / canvas_w
                rel_y = (mouse_pos[1] - self.editor_canvas_rect.y) / canvas_h
                base_x = rel_x * BASE_WIDTH
                base_y = rel_y * BASE_HEIGHT
                
                # 检查是否点击了已有的城堡
                clicked_castle = None
                for castle_data in self.editor_placed_castles:
                    cx = castle_data["x"] * (canvas_w / BASE_WIDTH)
                    cy = castle_data["y"] * (canvas_h / BASE_HEIGHT)
                    dist = math.hypot(mouse_pos[0] - cx, mouse_pos[1] - cy)
                    if dist < 60: # 点击容差
                        clicked_castle = castle_data
                        break
                
                if clicked_castle:
                    # 获取当前选中的类型数据
                    selected_item = self.editor_placeable_castles[self.editor_selected_type_idx]
                    selected_is_fortress = selected_item.get("is_fortress", False)
                    selected_is_player = selected_item["type"] in ["player", "fortress_player"]
                    
                    # 颜色切换逻辑：当右侧选中玩家颜色且点击的城堡类型匹配（普通/堡垒）且为中立时，改变其颜色
                    if selected_is_player:
                        clicked_is_fortress = clicked_castle.get("is_fortress", False)
                        # 类型必须匹配（都是普通或都是堡垒）
                        if clicked_is_fortress == selected_is_fortress:
                            # 如果点击的城堡是中立，则改为选中颜色
                            if clicked_castle.get("is_neutral", True):
                                clicked_castle["color"] = selected_item["color"]
                                clicked_castle["is_neutral"] = False
                                # 如果是玩家类型，还需要设置队伍
                                if selected_item["type"] == "player":
                                    for p in self.battle_participants:
                                        if p["color_index"] == selected_item["index"]:
                                            clicked_castle["team"] = p["team"]
                                            break
                                elif selected_item["type"] == "fortress_player":
                                    for p in self.battle_participants:
                                        if p["color_index"] == selected_item["index"]:
                                            clicked_castle["team"] = p["team"]
                                            break
                                # 颜色切换后取消选中状态（可选）
                                self.editor_selected_castle = None
                                return
                    
                    # 原有连线逻辑（仅当未触发颜色切换时才执行）
                    if self.editor_selected_castle is None:
                        # 选中第一个（但如果是颜色切换过的城堡，跳过选中）
                        self.editor_selected_castle = clicked_castle
                    else:
                        # 选中了第二个，尝试连线
                        if clicked_castle != self.editor_selected_castle:
                            # 检查是否已经连过
                            already_connected = False
                            for c1, c2 in self.editor_placed_roads:
                                if (c1 == clicked_castle and c2 == self.editor_selected_castle) or \
                                   (c2 == clicked_castle and c1 == self.editor_selected_castle):
                                    already_connected = True
                                    break
                            if not already_connected:
                                self.editor_placed_roads.append((self.editor_selected_castle, clicked_castle))
                        # 取消选中
                        self.editor_selected_castle = None
                else:
                    # 点击空白处，放置新城堡
                    self.editor_selected_castle = None # 取消选中
                    
                    # ================== 【安全检查】防止索引越界崩溃 ==================
                    # 1. 如果列表还没初始化，强制初始化（防止手速快在draw前点击）
                    if not self.editor_placeable_castles:
                        # 手动初始化一次列表
                        self.editor_placeable_castles.append({"type": "neutral", "color": COLOR_NEUTRAL})
                        used_colors = set()
                        for p in self.battle_participants:
                            if p["color_index"] != -1:
                                c = ALL_COLORS[p["color_index"]]
                                if c not in used_colors:
                                    self.editor_placeable_castles.append({"type": "player", "color": c, "index": p["color_index"]})
                                    used_colors.add(c)
                        self.editor_selected_type_idx = 0
                    
                    # 2. 如果索引越界，强制重置为0
                    if self.editor_selected_type_idx >= len(self.editor_placeable_castles):
                        self.editor_selected_type_idx = 0
                    # =====================================================================
                    
                    # 根据当前选中的类型确定放置的城堡属性
                    selected_type = getattr(self, "editor_selected_type", "normal_neutral")  # 默认普通中立
                    
                    # 初始化变量
                    is_fortress = False
                    is_large = False      # 关键修复：确保所有分支都有此变量
                    is_neutral = True
                    color = COLOR_NEUTRAL
                    army = 8
                    team = 0
                    
                    if selected_type == "normal_neutral":
                        is_fortress = False
                        is_neutral = True
                        color = COLOR_NEUTRAL
                        army = 8
                    elif selected_type == "large_neutral":
                        is_fortress = False
                        is_large = True
                        is_neutral = True
                        color = COLOR_NEUTRAL
                        army = 8
                    elif selected_type == "large_player":
                        is_fortress = False
                        is_large = True
                        is_neutral = False
                        player_idx = self.editor_available_player_indices[self.editor_selected_large_player_idx]
                        color = ALL_COLORS[player_idx]
                        army = 10
                        for p in self.battle_participants:
                            if p["color_index"] == player_idx:
                                team = p["team"]
                                break
                    elif selected_type == "normal_player":
                        is_fortress = False
                        is_neutral = False
                        player_idx = self.editor_available_player_indices[self.editor_selected_normal_player_idx]
                        color = ALL_COLORS[player_idx]
                        army = 10
                        # 获取队伍
                        for p in self.battle_participants:
                            if p["color_index"] == player_idx:
                                team = p["team"]
                                break
                    elif selected_type == "fortress_neutral":
                        is_fortress = True
                        is_neutral = True
                        color = COLOR_NEUTRAL
                        army = 8
                    elif selected_type == "fortress_player":
                        is_fortress = True
                        is_neutral = False
                        player_idx = self.editor_available_player_indices[self.editor_selected_fortress_player_idx]
                        color = ALL_COLORS[player_idx]
                        army = 10
                        for p in self.battle_participants:
                            if p["color_index"] == player_idx:
                                team = p["team"]
                                break
                    
                    new_castle = {
                        "x": base_x,
                        "y": base_y,
                        "color": color,
                        "is_neutral": is_neutral,
                        "is_fortress": is_fortress,
                        "is_large": is_large,
                        "army": army,
                        "team": team
                    }
                    
                    self.editor_placed_castles.append(new_castle)
                return
                    

        # =========================================================
        # ========== 新增：音效设置界面点击处理 ==========
        elif self.game_state == GAME_STATE_SOUND_SETTINGS:
            if "back_to_settings" in self.buttons and not self.buttons["back_to_settings"]["disabled"] and self.buttons["back_to_settings"]["rect"].collidepoint(mouse_pos):
                self.game_state = GAME_STATE_SETTINGS
                return
            
            # 检查是否点击了滑条
            if hasattr(self, "sound_slider_rect") and self.sound_slider_rect.collidepoint(mouse_pos):
                # 计算音量
                rel_x = mouse_pos[0] - self.sound_slider_rect.x
                new_volume = max(0.0, min(1.0, rel_x / self.sound_slider_rect.width))
                self.sfx_volume = new_volume
                self._update_sfx_volume() # 更新所有音效的音量
                # 播放点击音效作为试听
                self._play_cached_sound("click")
                return
        # ===========================================

    def run(self):
        while self.running:
            self.clock.tick(FPS)
            mouse_pos = pygame.mouse.get_pos()
            
            # 【核心修改】统一事件处理：所有事件仅在这里获取一次，避免重复消耗
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                
                # 键盘按键按下事件（原有逻辑完全保留）
                elif event.type == pygame.KEYDOWN:
                    # 处理KEY1（WASD+空格）发兵
                    if event.key == OP_KEY_MAPPING[OP_TYPE_KEY1]["send"]:
                        self.handle_keyboard_send(OP_TYPE_KEY1)
                    # 处理KEY2（小键盘）发兵
                    elif event.key == OP_KEY_MAPPING[OP_TYPE_KEY2]["send"]:
                        self.handle_keyboard_send(OP_TYPE_KEY2)
                    # 处理KEY3（IKLO+O）发兵
                    elif event.key == OP_KEY_MAPPING[OP_TYPE_KEY3]["send"]:
                        self.handle_keyboard_send(OP_TYPE_KEY3)
                    
                    # 其他键盘逻辑（R键重启、ESC键暂停等）
                    if event.key == pygame.K_r and self.game_over and self.game_state == GAME_STATE_PLAY:
                        self.reset_game()
                    elif event.key == pygame.K_ESCAPE:
                        if self.game_state == GAME_STATE_PLAY:
                            self.game_state = GAME_STATE_PAUSED
                        elif self.game_state == GAME_STATE_PAUSED:
                            self.game_state = GAME_STATE_PLAY
                        elif self.game_state in [GAME_STATE_RESOLUTION_SETTINGS, GAME_STATE_KEY_SETTINGS, GAME_STATE_COLOR_SETTINGS, GAME_STATE_SOUND_SETTINGS]:
                            # 【新增】把音效设置也加进去
                            self.game_state = GAME_STATE_SETTINGS if self.game_state in [GAME_STATE_RESOLUTION_SETTINGS, GAME_STATE_KEY_SETTINGS, GAME_STATE_SOUND_SETTINGS] else GAME_STATE_BATTLE_SETUP
                        elif self.game_state == GAME_STATE_SETTINGS:
                            self.game_state = GAME_STATE_MODE_SELECT
                    else:
                        self.handle_keyboard_input(event)
                
                # 【新增】统一处理手柄按键事件（原有逻辑保留）
                elif event.type == pygame.JOYBUTTONDOWN:
                    if event.button == JOYSTICK_BUTTON_SEND:
                        self.handle_keyboard_send(OP_TYPE_KEY3)
                
                # ========== 新增：鼠标移动事件（处理拖动调色盘/音量滑条） ==========
                elif event.type == pygame.MOUSEMOTION:
                    mouse_pos = event.pos
                    
                    # 1. 颜色设置界面拖动调色盘
                    if self.game_state == GAME_STATE_COLOR_SETTINGS:
                        # ... (保留原有的调色盘拖动代码) ...
                        # 拖动调色盘选色
                        if self.is_dragging_color_picker:
                            if self.color_picker_rect.collidepoint(mouse_pos):
                                rel_x = mouse_pos[0] - self.color_picker_rect.x
                                rel_y = mouse_pos[1] - self.color_picker_rect.y
                                s = max(0, min(1, rel_x / self.color_picker_rect.width))
                                v = max(0, min(1, 1 - (rel_y / self.color_picker_rect.height)))
                                # 获取当前色相
                                current_rgb = ALL_COLORS[self.current_edit_color_index]
                                current_color = pygame.Color(current_rgb[0], current_rgb[1], current_rgb[2])
                                h = current_color.hsva[0]
                                # 更新颜色
                                new_color = pygame.Color(0,0,0)
                                new_color.hsva = (h, s*100, v*100, 100)
                                ALL_COLORS[self.current_edit_color_index] = (new_color.r, new_color.g, new_color.b)
                        
                        # ... (保留原有的其他拖动代码) ...
                    
                    # ========== 【新增】音效设置界面拖动滑条 ==========
                    elif self.game_state == GAME_STATE_SOUND_SETTINGS:
                        # 检查鼠标左键是否按下（这里简化处理，只要在滑条上移动且是按下状态就响应）
                        # 由于 event 里没有按键状态，我们用 pygame.mouse.get_pressed() 检查
                        buttons = pygame.mouse.get_pressed()
                        if buttons[0]: # 左键按下
                            if hasattr(self, "sound_slider_rect") and self.sound_slider_rect.collidepoint(mouse_pos):
                                rel_x = mouse_pos[0] - self.sound_slider_rect.x
                                new_volume = max(0.0, min(1.0, rel_x / self.sound_slider_rect.width))
                                if abs(new_volume - self.sfx_volume) > 0.01: # 避免微小变动
                                    self.sfx_volume = new_volume
                                    self._update_sfx_volume()
                    
                    # 拖动调色盘选色
                    if self.is_dragging_color_picker:
                        if self.color_picker_rect.collidepoint(mouse_pos):
                            rel_x = mouse_pos[0] - self.color_picker_rect.x
                            rel_y = mouse_pos[1] - self.color_picker_rect.y
                            s = max(0, min(1, rel_x / self.color_picker_rect.width))
                            v = max(0, min(1, 1 - (rel_y / self.color_picker_rect.height)))
                            # 获取当前色相
                            current_rgb = ALL_COLORS[self.current_edit_color_index]
                            current_color = pygame.Color(current_rgb[0], current_rgb[1], current_rgb[2])
                            h = current_color.hsva[0]
                            # 更新颜色
                            new_color = pygame.Color(0,0,0)
                            new_color.hsva = (h, s*100, v*100, 100)
                            ALL_COLORS[self.current_edit_color_index] = (new_color.r, new_color.g, new_color.b)
                    
                    # 拖动色相条
                    elif self.is_dragging_hue_slider:
                        rel_y = mouse_pos[1] - self.hue_slider_rect.y
                        h = max(0, min(360, 360 * (rel_y / self.hue_slider_rect.height)))
                        # 同步饱和度和亮度
                        current_rgb = ALL_COLORS[self.current_edit_color_index]
                        current_color = pygame.Color(current_rgb[0], current_rgb[1], current_rgb[2])
                        _, s, v = current_color.hsva[:3]
                        # 更新颜色
                        new_color = pygame.Color(0,0,0)
                        new_color.hsva = (h, s, v, 100)
                        ALL_COLORS[self.current_edit_color_index] = (new_color.r, new_color.g, new_color.b)
                    
                    # 拖动R滑块
                    elif self.is_dragging_r_slider:
                        rel_x = max(self.r_slider_rect.left, min(self.r_slider_rect.right, mouse_pos[0])) - self.r_slider_rect.x
                        r = max(0, min(255, int(255 * (rel_x / self.r_slider_rect.width))))
                        current_rgb = list(ALL_COLORS[self.current_edit_color_index])
                        current_rgb[0] = r
                        ALL_COLORS[self.current_edit_color_index] = tuple(current_rgb)
                    
                    # 拖动G滑块
                    elif self.is_dragging_g_slider:
                        rel_x = max(self.g_slider_rect.left, min(self.g_slider_rect.right, mouse_pos[0])) - self.g_slider_rect.x
                        g = max(0, min(255, int(255 * (rel_x / self.g_slider_rect.width))))
                        current_rgb = list(ALL_COLORS[self.current_edit_color_index])
                        current_rgb[1] = g
                        ALL_COLORS[self.current_edit_color_index] = tuple(current_rgb)
                    
                    # 拖动B滑块
                    elif self.is_dragging_b_slider:
                        rel_x = max(self.b_slider_rect.left, min(self.b_slider_rect.right, mouse_pos[0])) - self.b_slider_rect.x
                        b = max(0, min(255, int(255 * (rel_x / self.b_slider_rect.width))))
                        current_rgb = list(ALL_COLORS[self.current_edit_color_index])
                        current_rgb[2] = b
                        ALL_COLORS[self.current_edit_color_index] = tuple(current_rgb)
                
                # ========== 新增：鼠标松开事件（重置所有拖动状态） ==========
                elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                    self.is_dragging_color_picker = False
                    self.is_dragging_hue_slider = False
                    self.is_dragging_r_slider = False
                    self.is_dragging_g_slider = False
                    self.is_dragging_b_slider = False
                
                # 原有鼠标点击事件（完全保留）
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.handle_click(mouse_pos)
                
                # ========== 修复：自定义地图编辑器右键删除城堡 ==========
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                    # 仅在地图编辑器界面、菜单未弹出时处理右键
                    if self.game_state == GAME_STATE_MAP_EDITOR and not self.editor_show_menu:
                        mouse_pos = event.pos
                        # 【修复1】实时计算画布范围，不依赖绘制阶段的属性，避免时序问题
                        if self.editor_panel_collapsed:
                            canvas_width = self.screen_width
                            canvas_height = self.screen_height
                        else:
                            canvas_width = int(self.screen_width * 0.75)
                            canvas_height = self.screen_height
                        canvas_rect = pygame.Rect(0, 0, canvas_width, canvas_height)
                        
                        # 检查是否点击在画布内
                        if canvas_rect.collidepoint(mouse_pos):
                            # 查找点击的城堡
                            clicked_castle = None
                            for castle_data in self.editor_placed_castles:
                                # 计算城堡在当前屏幕的实际坐标，和绘制逻辑完全一致
                                castle_screen_x = (castle_data["x"] / BASE_WIDTH) * canvas_width
                                castle_screen_y = (castle_data["y"] / BASE_HEIGHT) * canvas_height
                                # 计算点击距离，和左键选中保持一致的容差
                                dist = math.hypot(mouse_pos[0] - castle_screen_x, mouse_pos[1] - castle_screen_y)
                                if dist < 60:
                                    clicked_castle = castle_data
                                    break
                            
                            if clicked_castle:
                                # 1. 安全删除城堡，加异常捕获防止报错
                                try:
                                    self.editor_placed_castles.remove(clicked_castle)
                                except ValueError:
                                    continue
                                # 2. 同步删除所有和该城堡关联的道路
                                new_road_list = []
                                for road_pair in self.editor_placed_roads:
                                    c1, c2 = road_pair
                                    if c1 != clicked_castle and c2 != clicked_castle:
                                        new_road_list.append(road_pair)
                                self.editor_placed_roads = new_road_list
                                # 3. 取消选中状态（如果删除的是正在选中的城堡）
                                if self.editor_selected_castle == clicked_castle:
                                    self.editor_selected_castle = None
                    # 【修复2】删除了致命的return！绝对不能在这里加return，会直接退出游戏主循环
            
            # 手柄摇杆输入处理（仅处理移动，不处理按键）
            self.handle_joystick_input()
            # 更新键盘虚拟光标位置（保留原有逻辑）
            self.update_virtual_cursors()
            
            # 游戏逻辑更新（保留原有逻辑）
            if self.game_state == GAME_STATE_PLAY and not self.game_over:
                for castle in self.castles:
                    castle.update()
                self.update_ai()
                self.update_soldiers()
                self.check_win_condition()
            
            # 绘制（保留原有逻辑）
            self.draw_game()
        
        pygame.quit()

    # ================== 【1.0版本优化】新增：性能与资源管理模块 ==================
    
    def _init_performance_resources(self):
        """
        【初始化】在 __init__ 的最后调用此方法
        作用：预加载资源、开启性能优化开关
        """
        # 1. 开启Pygame硬件加速（如果显示驱动支持）
        import os
        os.environ['SDL_VIDEO_CENTERED'] = '1' # 窗口居中
        
        # 2. 初始化资源缓存字典
        self._resource_cache = {
            "fonts": {},   # 字体缓存
            "sounds": {}   # 音效缓存
        }
        
        # 3. 性能监控变量
        self._perf_last_fps_time = 0
        self._perf_frame_count = 0
        self._show_fps_debug = False # 设为 True 可在左上角显示帧率
        
        # 4. 尝试预加载音效到缓存（解决卡顿）
        self._cache_sound("click", "click.wav")
        self._cache_sound("send", "send.wav")
        self._cache_sound("win", "win.wav")

    def _cache_sound(self, name, filepath):
        """【内部工具】安全加载音效到内存，失败不报错"""
        try:
            import os
            if os.path.exists(filepath):
                snd = pygame.mixer.Sound(filepath)
                # 【确保】加载时就设置当前音量
                if hasattr(self, "sfx_volume"):
                    snd.set_volume(self.sfx_volume)
                else:
                    snd.set_volume(0.7) # 默认音量
                self._resource_cache["sounds"][name] = snd
        except:
            pass

    def _play_cached_sound(self, name):
        """
        【替换原有 _play_sfx】请把你代码里的 self._play_sfx 换成这个
        作用：从缓存播放，无IO延迟
        """
        if name in self._resource_cache["sounds"]:
            try:
                self._resource_cache["sounds"][name].play()
            except:
                pass

    def _get_cached_font(self, size, bold=False):
        """
        【新增工具】在 draw_xxx 里用这个代替 pygame.font.SysFont
        作用：避免每帧重复创建字体对象导致的卡顿
        """
        key = f"{size}_{bold}"
        if key not in self._resource_cache["fonts"]:
            try:
                font = pygame.font.SysFont(["SimHei", "Microsoft YaHei", "Arial"], size, bold=bold)
            except:
                font = pygame.font.Font(None, size)
            self._resource_cache["fonts"][key] = font
        return self._resource_cache["fonts"][key]

    def _render_perf_debug(self):
        """
        【调试工具】在 draw_game() 的最后调用（在 pygame.display.flip() 之前）
        作用:左上角显示当前FPS和内存占用
        """
        if not self._show_fps_debug:
            return
            
        current_time = pygame.time.get_ticks()
        self._perf_frame_count += 1
        
        # 每秒更新一次FPS显示
        if current_time - self._perf_last_fps_time > 1000:
            fps = self._perf_frame_count
            self._perf_fps_text = f"FPS: {fps}"
            self._perf_frame_count = 0
            self._perf_last_fps_time = current_time
            
            # 尝试获取内存占用（需要 psutil 库，没有则忽略）
            try:
                import psutil
                process = psutil.Process()
                mem_mb = process.memory_info().rss / 1024 / 1024
                self._perf_fps_text += f" | Mem: {mem_mb:.1f}MB"
            except:
                pass

        # 绘制调试信息
        if hasattr(self, "_perf_fps_text"):
            font = self._get_cached_font(24)
            text_surf = font.render(self._perf_fps_text, True, (0, 255, 0)) # 绿色文字
            # 绘制半透明背景
            bg_rect = text_surf.get_rect(topleft=(10, 10))
            bg_rect.inflate_ip(20, 10)
            s = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
            s.fill((0, 0, 0, 180)) # 黑色半透明
            self.screen.blit(s, bg_rect.topleft)
            # 绘制文字
            self.screen.blit(text_surf, (20, 15))

    # =========================================================================

if __name__ == "__main__":
    game = HexCastleGame()
    game.run()


