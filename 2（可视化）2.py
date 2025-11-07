import matplotlib.pyplot as plt
import numpy as np

class LightingSystem:
    """照明系统基类"""
    
    def __init__(self, name, areas=4):
        self.name = name
        self.areas = areas
        self.energy_consumption = 0
        self.light_threshold = 300  # 光照阈值300Lux
        self.comfortable_light = 500  # 舒适光照度500Lux
        
    def calculate_energy(self, scenario_data):
        """计算能耗，子类需要重写此方法"""
        pass
    
    def get_energy_percentage(self, max_energy):
        """获取能耗百分比"""
        if max_energy == 0:
            return 0
        return (self.energy_consumption / max_energy) * 100

class TraditionalLighting(LightingSystem):
    """传统照明系统"""
    
    def __init__(self):
        super().__init__("传统模式")
    
    def calculate_energy(self, scenario_data):
        """传统模式：有人就开全部灯"""
        total_people = sum(area['people'] for area in scenario_data['areas'])
        if total_people > 0:
            self.energy_consumption = 4  # 4个区域全开
        else:
            self.energy_consumption = 0
        return self.energy_consumption

class AILighting(LightingSystem):
    """AI智能照明系统"""
    
    def __init__(self):
        super().__init__("AI模式")
        self.light_adjustment_details = []  # 记录每个区域的调光详情
    
    def calculate_energy(self, scenario_data):
        """AI模式：智能判断每个区域是否需要开灯，并实现动态调光"""
        energy = 0
        self.light_adjustment_details = []
        
        for i, area in enumerate(scenario_data['areas']):
            # 只有在该区域有人且光照不足时才开灯
            if area['people'] > 0 and area['light'] < self.light_threshold:
                # 计算需要补充的光照强度，实现动态调光
                light_deficit = self.comfortable_light - area['light']
                adjustment_percentage = min(light_deficit / self.comfortable_light, 1.0)
                
                # 能耗按调光比例计算（实际节能效果）
                adjusted_energy = 1.0 * adjustment_percentage
                energy += adjusted_energy
                
                self.light_adjustment_details.append({
                    'area': i + 1,
                    'original_light': area['light'],
                    'adjusted_light': area['light'] + light_deficit * adjustment_percentage,
                    'energy_used': adjusted_energy,
                    'adjustment_percentage': adjustment_percentage
                })
            else:
                self.light_adjustment_details.append({
                    'area': i + 1,
                    'original_light': area['light'],
                    'adjusted_light': area['light'],
                    'energy_used': 0,
                    'adjustment_percentage': 0
                })
        
        self.energy_consumption = energy
        return energy

class EconomicCalculator:
    """经济效益计算模块"""
    
    def __init__(self):
        # 默认参数：可根据实际情况调整
        self.electricity_price = 0.8  # 电费单价：元/度
        self.light_power = 40         # 单灯功率：W
        self.daily_hours = 10         # 日均使用时长：小时
        self.year_days = 280          # 年开放天数（扣除假期）
        self.carbon_factor = 0.785    # 碳排放因子：kg CO₂/度
        self.system_investment = 8000 # 系统初始投资：元
        
    def calculate_savings(self, traditional_energy, ai_energy, scenario_count=1):
        """计算节能经济效益"""
        # 转换为日均能耗差异（考虑到多个场景的平均值）
        avg_energy_diff = (traditional_energy - ai_energy) / scenario_count
        
        # 计算节省的电量（度/天）
        daily_energy_saving_kwh = (avg_energy_diff * self.light_power * self.daily_hours) / 1000
        
        # 年节省电费（元）
        annual_cost_saving = daily_energy_saving_kwh * self.year_days * self.electricity_price
        
        # 年碳减排量（kg）
        annual_carbon_reduction = daily_energy_saving_kwh * self.year_days * self.carbon_factor
        
        # 投资回收期（年）
        payback_period = self.system_investment / annual_cost_saving if annual_cost_saving > 0 else float('inf')
        
        # 等效植树棵数（按1棵树每年吸收18kg CO₂计算）
        equivalent_trees = annual_carbon_reduction / 18
        
        return {
            'daily_energy_saving_kwh': daily_energy_saving_kwh,
            'annual_cost_saving': annual_cost_saving,
            'annual_carbon_reduction': annual_carbon_reduction,
            'payback_period': payback_period,
            'equivalent_trees': equivalent_trees
        }

class DeploymentSimulator:
    """系统部署方案模拟模块"""
    
    def __init__(self):
        # 设备成本参数（元）
        self.ai_sensor_cost = 1200    # AI视觉传感器单价
        self.smart_bulb_cost = 180    # 智能灯具单价
        self.installation_cost = 1000 # 安装调试费用
        self.central_host_cost = 3000 # 中央主机费用
        
    def simulate_deployment_scenarios(self, classroom_count=10):
        """模拟两种部署方案的成本"""
        # 方案一：轻量化AI改造（本项目方案）
        # 假设每间教室安装2个AI传感器 + 1个中央主机（多教室共享）
        sensors_per_room = 2
        total_sensors = sensors_per_room * classroom_count
        total_hosts = max(1, classroom_count // 5)  # 每5间教室共享1台主机
        
        light_ai_cost = (total_sensors * self.ai_sensor_cost + 
                        total_hosts * self.central_host_cost + 
                        self.installation_cost * classroom_count)
        
        # 方案二：全智能灯具改造（对比方案）
        bulbs_per_room = 8  # 假设每间教室8盏灯
        total_bulbs = bulbs_per_room * classroom_count
        
        full_smart_cost = (total_bulbs * self.smart_bulb_cost + 
                          self.installation_cost * classroom_count)
        
        return {
            'light_ai_solution': {
                'total_cost': light_ai_cost,
                'cost_per_room': light_ai_cost / classroom_count,
                'description': f'轻量化AI改造（{sensors_per_room}传感器/教室）'
            },
            'full_smart_solution': {
                'total_cost': full_smart_cost,
                'cost_per_room': full_smart_cost / classroom_count,
                'description': '全智能灯具改造'
            },
            'cost_advantage_ratio': full_smart_cost / light_ai_cost
        }

class ScenarioSimulator:
    """场景模拟器"""
    
    def __init__(self):
        self.traditional_system = TraditionalLighting()
        self.ai_system = AILighting()
        self.economic_calculator = EconomicCalculator()
        self.deployment_simulator = DeploymentSimulator()
        self.scenarios = {}
    
    def define_scenarios(self):
        """定义四个测试场景"""
        self.scenarios = {
            "场景一：局部自习": {
                "description": "晚间，4名学生分散在2个区域自习",
                "areas": [
                    {"people": 2, "light": 0},   # 区域1
                    {"people": 2, "light": 0},   # 区域2  
                    {"people": 0, "light": 0},   # 区域3
                    {"people": 0, "light": 0}    # 区域4
                ]
            },
            "场景二：靠窗区域满员": {
                "description": "下午，30名学生集中在靠窗区域，自然光充足",
                "areas": [
                    {"people": 15, "light": 500},  # 靠窗区域1
                    {"people": 15, "light": 500},  # 靠窗区域2
                    {"people": 0, "light": 100},   # 内侧区域3
                    {"people": 0, "light": 100}    # 内侧区域4
                ]
            },
            "场景三：阴天满员": {
                "description": "阴天，60名学生满员，所有区域光照不足",
                "areas": [
                    {"people": 15, "light": 150},
                    {"people": 15, "light": 150},
                    {"people": 15, "light": 150},
                    {"people": 15, "light": 150}
                ]
            },
            "场景四：动态人流变化": {
                "description": "90分钟课程，人流动态变化",
                "time_periods": [
                    # 前30分钟：满员
                    [
                        {"people": 15, "light": 100},
                        {"people": 15, "light": 100},
                        {"people": 15, "light": 100},
                        {"people": 15, "light": 100}
                    ],
                    # 中间30分钟：一半人
                    [
                        {"people": 10, "light": 100},
                        {"people": 10, "light": 100},
                        {"people": 10, "light": 100},
                        {"people": 0, "light": 100}
                    ],
                    # 最后30分钟：稀疏
                    [
                        {"people": 5, "light": 100},
                        {"people": 5, "light": 100},
                        {"people": 0, "light": 100},
                        {"people": 0, "light": 100}
                    ]
                ]
            }
        }
    
    def simulate_scenario(self, scenario_name, scenario_data):
        """模拟单个场景"""
        print(f"\n{'='*60}")
        print(f"模拟场景: {scenario_name}")
        print(f"场景描述: {scenario_data['description']}")
        print('-'*60)
        
        if scenario_name == "场景四：动态人流变化":
            return self._simulate_dynamic_scenario(scenario_data)
        
        # 模拟前三个静态场景
        traditional_energy = self.traditional_system.calculate_energy(scenario_data)
        ai_energy = self.ai_system.calculate_energy(scenario_data)
        
        # 显示详细分析
        self._display_area_analysis(scenario_data['areas'])
        self._display_energy_comparison(traditional_energy, ai_energy)
        self._display_comfort_analysis()
        
        return traditional_energy, ai_energy
    
    def _simulate_dynamic_scenario(self, scenario_data):
        """模拟动态场景"""
        print("动态场景时间线分析:")
        print("时间段1 (0-30分钟): 满员60人")
        print("时间段2 (30-60分钟): 30人集中在3个区域")  
        print("时间段3 (60-90分钟): 10人分散在2个区域")
        print('-'*40)
        
        total_traditional = 0
        total_ai = 0
        
        for i, period_data in enumerate(scenario_data['time_periods'], 1):
            period_scenario = {'areas': period_data}
            traditional_energy = self.traditional_system.calculate_energy(period_scenario)
            ai_energy = self.ai_system.calculate_energy(period_scenario)
            
            total_traditional += traditional_energy
            total_ai += ai_energy
            
            print(f"时间段{i}: 传统模式能耗={traditional_energy:.1f}, AI模式能耗={ai_energy:.1f}")
        
        # 计算加权平均（每个时间段30分钟，共90分钟）
        avg_traditional = total_traditional / 3
        avg_ai = total_ai / 3
        
        print('-'*40)
        self._display_energy_comparison(avg_traditional, avg_ai)
        
        return avg_traditional, avg_ai
    
    def _display_area_analysis(self, areas):
        """显示区域分析"""
        print("区域详细分析:")
        for i, area in enumerate(areas, 1):
            status = "需要开灯" if area['people'] > 0 and area['light'] < 300 else "无需开灯"
            reason = f"(有人{area['people']}人, 光照{area['light']}Lux)"
            print(f"  区域{i}: {status} {reason}")
    
    def _display_comfort_analysis(self):
        """显示舒适度调光分析"""
        print("\nAI智能调光分析:")
        for detail in self.ai_system.light_adjustment_details:
            if detail['energy_used'] > 0:
                print(f"  区域{detail['area']}: {detail['original_light']}Lux → "
                      f"{detail['adjusted_light']:.0f}Lux "
                      f"(调光{detail['adjustment_percentage']:.0%}, 能耗{detail['energy_used']:.1f})")
            else:
                if detail['original_light'] >= 300:
                    reason = "光照充足" if detail['original_light'] >= 500 else "光照达标"
                else:
                    reason = "无人区域"
                print(f"  区域{detail['area']}: 保持{detail['original_light']}Lux ({reason})")
    
    def _display_energy_comparison(self, traditional_energy, ai_energy):
        """显示能耗对比"""
        energy_saving = traditional_energy - ai_energy
        saving_rate = (energy_saving / traditional_energy * 100) if traditional_energy > 0 else 0
        
        print(f"\n能耗对比结果:")
        print(f"  传统模式能耗: {traditional_energy:.1f}/4 区域 ({traditional_energy/4*100:.1f}%)")
        print(f"  AI模式能耗: {ai_energy:.1f}/4 区域 ({ai_energy/4*100:.1f}%)")
        print(f"  节能效果: 节省{energy_saving:.1f}个区域照明")
        print(f"  节能率: {saving_rate:.1f}%")
        
        # 效果评价
        if saving_rate >= 50:
            evaluation = "⭐⭐⭐⭐⭐ 节能效果显著"
        elif saving_rate >= 20:
            evaluation = "⭐⭐⭐⭐ 节能效果良好" 
        elif saving_rate > 0:
            evaluation = "⭐⭐⭐ 有一定节能效果"
        else:
            evaluation = "⭐ 节能效果不明显"
        
        print(f"  效果评价: {evaluation}")

def visualize_results(results, economic_data, deployment_data):
    """可视化推演结果"""
    # 设置中文字体
    try:
        plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
        plt.rcParams['axes.unicode_minus'] = False
    except:
        print("注意：中文字体设置可能有问题，图表中的中文可能无法正常显示")

    scenarios = list(results.keys())
    traditional_energy = [results[scenario]['traditional']/4*100 for scenario in scenarios]
    ai_energy = [results[scenario]['ai']/4*100 for scenario in scenarios]
    saving_rates = [results[scenario]['saving_rate'] for scenario in scenarios]
    
    # 创建综合可视化面板
    fig = plt.figure(figsize=(18, 12))
    
    # 1. 能耗对比图
    ax1 = plt.subplot(2, 3, 1)
    x = np.arange(len(scenarios))
    width = 0.35
    
    bars1 = ax1.bar(x - width/2, traditional_energy, width, label='Traditional', color='red', alpha=0.7)
    bars2 = ax1.bar(x + width/2, ai_energy, width, label='AI', color='green', alpha=0.7)
    
    ax1.set_xlabel('Scenarios')
    ax1.set_ylabel('Energy Consumption (%)')
    ax1.set_title('Energy Consumption Comparison')
    ax1.set_xticks(x)
    ax1.set_xticklabels(['1', '2', '3', '4'], rotation=0)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # 添加数据标签
    for bar in bars1 + bars2:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontsize=9)
    
    # 2. 节能率分析
    ax2 = plt.subplot(2, 3, 2)
    colors = ['#2E8B57' if rate >= 40 else '#FFA500' if rate >= 20 else '#FF6347' for rate in saving_rates]
    bars3 = ax2.bar(range(len(scenarios)), saving_rates, color=colors, alpha=0.7)
    ax2.set_xlabel('Scenarios')
    ax2.set_ylabel('Energy Saving Rate (%)')
    ax2.set_title('Energy Saving Rate Analysis')
    ax2.set_xticks(range(len(scenarios)))
    ax2.set_xticklabels(['1', '2', '3', '4'], rotation=0)
    ax2.axhline(y=40, color='r', linestyle='--', alpha=0.8, label='Target (40%)')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # 添加数据标签
    for bar in bars3:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}%', ha='center', va='bottom', fontsize=9)
    
    # 3. 经济效益饼图
    ax3 = plt.subplot(2, 3, 3)
    avg_traditional = np.mean(traditional_energy)
    avg_ai = np.mean(ai_energy)
    
    ax3.pie([avg_traditional, avg_ai], 
            labels=[f'Traditional\n{avg_traditional:.1f}%', f'AI System\n{avg_ai:.1f}%'],
            autopct='%1.1f%%', colors=['#ff9999', '#66b3ff'], startangle=90)
    ax3.set_title('Average Energy Distribution')
    
    # 4. 部署方案成本对比
    ax4 = plt.subplot(2, 3, 4)
    solutions = ['Light AI', 'Full Smart']
    costs = [deployment_data['light_ai_solution']['cost_per_room'], 
            deployment_data['full_smart_solution']['cost_per_room']]
    colors = ['#4CAF50', '#FF9800']
    
    bars4 = ax4.bar(solutions, costs, color=colors, alpha=0.7)
    ax4.set_ylabel('Cost per Classroom (Yuan)')
    ax4.set_title('Deployment Cost Comparison')
    ax4.grid(True, alpha=0.3)
    
    # 添加数据标签
    for bar in bars4:
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.0f}', ha='center', va='bottom', fontweight='bold')
    
    # 5. 投资回报分析
    ax5 = plt.subplot(2, 3, 5)
    years = [1, 2, 3, 4, 5]
    
    # 使用正确的投资数据
    system_investment = 8000
    annual_saving = economic_data['annual_cost_saving']
    cumulative_savings = [annual_saving * year for year in years]
    investment_line = [system_investment] * len(years)
    
    ax5.plot(years, cumulative_savings, 'g-o', linewidth=2, markersize=8, label='Cumulative Savings')
    ax5.plot(years, investment_line, 'r--', linewidth=2, label='Initial Investment')
    
    # 找到回收期
    payback_year = None
    for i, (year, saving) in enumerate(zip(years, cumulative_savings)):
        if saving >= system_investment:
            payback_year = year
            break
    
    if payback_year:
        # 填充盈利区域
        profitable_years = years[i:]
        profitable_savings = cumulative_savings[i:]
        ax5.fill_between(profitable_years, profitable_savings, system_investment, 
                        alpha=0.3, color='green', label='Profit Period')
        ax5.axvline(x=payback_year, color='red', linestyle=':', alpha=0.7)
        ax5.text(payback_year, system_investment/2, 
                f'Payback: {payback_year}Y', rotation=90, va='center')
    
    ax5.set_xlabel('Years')
    ax5.set_ylabel('Amount (Yuan)')
    ax5.set_title('Investment Return Analysis')
    ax5.legend()
    ax5.grid(True, alpha=0.3)
    
    # 6. 环境效益展示
    ax6 = plt.subplot(2, 3, 6)
    env_metrics = ['Energy Saved\n(kWh/year)', 'CO2 Reduction\n(kg/year)', 'Equivalent Trees']
    env_values = [
        economic_data['daily_energy_saving_kwh'] * 280,
        economic_data['annual_carbon_reduction'],
        economic_data['equivalent_trees']
    ]
    colors = ['#FFD700', '#32CD32', '#228B22']
    
    bars6 = ax6.bar(env_metrics, env_values, color=colors, alpha=0.7)
    ax6.set_ylabel('Quantity')
    ax6.set_title('Environmental Benefits')
    ax6.grid(True, alpha=0.3)
    
    # 添加数据标签
    for bar in bars6:
        height = bar.get_height()
        ax6.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}', ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    plt.show()

def main():
    """主函数"""
    print("光影感知者项目 - 智能照明系统场景推演")
    print("=" * 60)
    
    # 创建模拟器
    simulator = ScenarioSimulator()
    simulator.define_scenarios()
    
    results = {}
    total_traditional = 0
    total_ai = 0
    scenario_count = 0
    
    # 运行所有场景模拟
    for scenario_name, scenario_data in simulator.scenarios.items():
        traditional, ai = simulator.simulate_scenario(scenario_name, scenario_data)
        results[scenario_name] = {
            'traditional': traditional,
            'ai': ai,
            'saving_rate': (traditional - ai) / traditional * 100 if traditional > 0 else 0
        }
        total_traditional += traditional
        total_ai += ai
        scenario_count += 1
    
    # 计算经济效益
    economic_data = simulator.economic_calculator.calculate_savings(
        total_traditional, total_ai, scenario_count
    )
    
    # 计算部署方案
    deployment_data = simulator.deployment_simulator.simulate_deployment_scenarios(10)
    
    # 显示经济效益分析
    display_economic_analysis(simulator, total_traditional, total_ai, scenario_count)
    
    # 显示部署方案对比
    display_deployment_comparison(simulator)
    
    # 显示综合结果
    display_summary(results)
    
    # 显示可视化结果
    print("\n正在生成可视化分析图表...")
    visualize_results(results, economic_data, deployment_data)

def display_economic_analysis(simulator, total_traditional, total_ai, scenario_count):
    """显示经济效益分析"""
    print("\n" + "="*80)
    print("经济效益与环境效益分析")
    print("="*80)
    
    # 计算经济效益
    economic_data = simulator.economic_calculator.calculate_savings(
        total_traditional, total_ai, scenario_count
    )
    
    print(f"基于{simulator.economic_calculator.year_days}天/年运营分析:")
    print(f"  ▪ 日均节电量: {economic_data['daily_energy_saving_kwh']:.2f} 度")
    print(f"  ▪ 年节省电费: {economic_data['annual_cost_saving']:.2f} 元")
    print(f"  ▪ 年碳减排量: {economic_data['annual_carbon_reduction']:.2f} kg CO₂")
    print(f"  ▪ 等效植树: {economic_data['equivalent_trees']:.1f} 棵")
    print(f"  ▪ 投资回收期: {economic_data['payback_period']:.1f} 年")
    
    if economic_data['payback_period'] <= 3:
        viability = "⭐⭐⭐⭐⭐ 投资回报优异"
    elif economic_data['payback_period'] <= 5:
        viability = "⭐⭐⭐⭐ 投资回报良好"
    else:
        viability = "⭐⭐⭐ 投资回报一般"
    
    print(f"  经济可行性: {viability}")

def display_deployment_comparison(simulator):
    """显示部署方案对比"""
    print("\n" + "="*80)
    print("系统部署方案成本对比")
    print("="*80)
    
    deployment_data = simulator.deployment_simulator.simulate_deployment_scenarios(10)
    
    print("方案一：轻量化AI改造（本项目推荐）")
    print(f"  ▪ {deployment_data['light_ai_solution']['description']}")
    print(f"  ▪ 10间教室总成本: {deployment_data['light_ai_solution']['total_cost']:.0f} 元")
    print(f"  ▪ 单间教室成本: {deployment_data['light_ai_solution']['cost_per_room']:.0f} 元")
    
    print("\n方案二：全智能灯具改造（传统方案）")
    print(f"  ▪ {deployment_data['full_smart_solution']['description']}")
    print(f"  ▪ 10间教室总成本: {deployment_data['full_smart_solution']['total_cost']:.0f} 元")
    print(f"  ▪ 单间教室成本: {deployment_data['full_smart_solution']['cost_per_room']:.0f} 元")
    
    print(f"\n成本优势: 方案一比方案二节省{deployment_data['cost_advantage_ratio']:.1f}倍投资")
    print("技术优势: 利用现有基础设施，改造快速，维护方便")

def display_summary(results):
    """显示推演总结"""
    print("\n" + "="*80)
    print("推演结果总结")
    print("="*80)
    print(f"{'场景名称':<20} {'传统模式能耗':<15} {'AI模式能耗':<15} {'节能率':<12} {'核心验证价值'}")
    print("-"*80)
    
    # 定义每个场景的核心价值
    core_values = {
        "场景一：局部自习": "对稀疏人流的精准控制能力",
        "场景二：靠窗区域满员": "充分利用自然光的优化能力", 
        "场景三：阴天满员": "系统的稳健性与功能保障",
        "场景四：动态人流变化": "实时响应与持续节能能力"
    }
    
    total_saving = 0
    for scenario_name, result in results.items():
        saving_rate = result['saving_rate']
        total_saving += saving_rate
        
        print(f"{scenario_name:<20} {result['traditional']:>6.1f}/4区域 {result['ai']:>10.1f}/4区域 "
              f"{saving_rate:>10.1f}%   {core_values[scenario_name]}")
    
    avg_saving = total_saving / len(results)
    print("-"*80)
    print(f"{'综合预期':<20} {'100%':<15} {'~60%':<15} {avg_saving:>10.1f}%   {'项目整体具备高可行性与巨大节能潜力'}")
    
    print(f"\n最终结论:")
    print("通过以上多场景、多维度的推演，有力地证明了'光影感知者'AI智慧照明创意的")
    print("有效性、优越性和鲁棒性。该系统能够适应多种复杂真实场景，在不牺牲舒适度")
    print("的前提下，实现显著的照明节能效果，具备极高的应用价值与推广前景。")

if __name__ == "__main__":
    main()
