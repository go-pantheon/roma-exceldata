<div align="center">
  <h1>🔰 Roma Excel Data</h1>
  <p><em>游戏配置表演示项目 - go-pantheon 生态系统的Excel配置文件示例</em></p>
</div>

<p align="center">
  <a href="README.md">English</a> | <a href="README-zh.md">中文</a>
</p>

---

## 🎯 项目概述

**Roma Excel Data** 是 [roma](https://github.com/go-pantheon/roma) 游戏服务框架的Excel配置表演示项目，展示了如何使用Excel文件管理游戏数据配置。项目使用 **vulcan** 代码生成工具，可以将Excel配置表自动转换为JSON数据文件和Go代码，实现配置数据的高效管理和访问。

## 关于 go-pantheon 生态系统

**go-pantheon** 是一个开箱即用的游戏服务器框架，基于微服务架构提供高性能、高可用的游戏服务器集群解决方案。Roma Excel Data 作为配置表项目，作为游戏配置数据来源，与 Roma 及其他核心服务协作构成完整的游戏服务生态系统：

- **Roma**: 游戏核心逻辑服务
- **Janus**: 网关服务，负责客户端连接处理和请求转发
- **Lares**: 账户服务，负责用户认证和账户管理
- **Senate**: 后台管理服务，提供运营管理接口

## 🏗️ 核心特性

- ✅ **多种表格类型**：支持2D表格(Table)和键值对表格(KV)
- ✅ **丰富数据类型**：支持int、float、string、bool、array、map等多种数据格式
- ✅ **关系型配置**：支持数据表之间的一对多、多对一、多对多关系
- ✅ **数据验证**：内置配置数据验证规则，确保数据正确性
- ✅ **公式计算**：支持通用数学公式和自定义字段生成类型
- ✅ **增量生成**：支持增强代码生成，提供业务逻辑扩展能力

## 🔧 工具链架构

### Vulcan 代码生成工具

Vulcan是Roma框架的核心代码生成工具，包含三个主要组件：

#### 1. 📄 JSON生成器 (`gen-data-json`)
```bash
# 将Excel文件转换为JSON数据文件
vulcan/app/gamedata/cmd/json
```
- **输入**：`exceldata/excel/` 目录下的Excel文件
- **输出**：`gen/gamedata/json/` 目录下的JSON文件
- **功能**：解析Excel表格，生成结构化的JSON数据文件

#### 2. 🏗️ Base代码生成器 (`gen-data-base`)
```bash
# 生成解析JSON文件的Go基础代码
vulcan/app/gamedata/cmd/base
```
- **输入**：Excel文件的元数据和结构信息
- **输出**：`gen/gamedata/base/` 目录下的Go代码文件
- **功能**：生成数据结构定义和JSON解析逻辑

#### 3. 🎮 Data增强代码生成器 (`gen-datas`)
```bash
# 生成带业务逻辑的增强Go代码
vulcan/app/gamedata/cmd/data
```
- **输入**：Excel文件和base代码
- **输出**：`gamedata/` 目录下的 `*_gen.go` 文件
- **功能**：生成带有关系映射、数据验证和业务逻辑的增强代码

## 📁 项目结构详解

```
roma-exceldata/
├── excel/                     # Excel配置文件目录
│   ├── Hero/                  # 英雄模块配置
│   │   └── hero.xlsx         # 英雄数据表
│   ├── Property/              # 属性模块配置
│   │   └── Attribute.xlsx    # 属性和公式配置
│   ├── Recharge/              # 充值模块配置
│   │   └── Recharge.xlsx     # 充值产品配置
│   └── Resource/              # 资源模块配置
│       └── item.xlsx         # 道具和礼包配置
│
├── gen/gamedata/              # 生成的代码目录
│   ├── json/                  # JSON数据文件
│   │   ├── HeroBase.json     # 英雄基础数据
│   │   ├── ResourceItem.json # 道具数据
│   │   └── ...
│   └── base/                  # 基础Go代码
│       ├── hero/             # 英雄模块代码
│       ├── resource/         # 资源模块代码
│       └── loader_gen.go     # 数据加载器
│
└── gamedata/                  # 增强业务代码目录
    ├── hero_base_gen.go      # 英雄数据增强代码
    ├── hero_base.go          # 英雄数据扩展代码
    ├── resource_item_gen.go  # 道具数据增强代码
    ├── resource_item.go      # 道具数据扩展代码
    └── loader_gen.go         # 数据加载管理器
```

## 📋 Excel配置规则

### 🏷️ 表格类型标识

Excel表格的A1单元格用于标识表格类型：

- **`table_{名称}`**：2D数据表格，如 `table_base`
- **`kv_{名称}`**：键值对配置表格，如 `kv_constant`

### 📊 Table类型表格结构

Table类型表格包含以下几个关键行：

```
| A          | B              | C         | D                      | E                          | F          | G                |
| ---------- | -------------- | --------- | ---------------------- | -------------------------- | ---------- | ---------------- |
| table_base | Hero ID        | Hero Name | Type                   | Value                      | Quality    | Pieces To Unlock |
| name       | Id             | Name      | Joined#HeroLevel_Level | JoinedList#HeroSkill_Skill | QualityInt | Type#Costs_Cost  |
| proto      | Id             | Name      | Level                  | Skill                      | Quality    | Pieces           |
| condition  |                |           |                        |                            |            |                  |
| type       | int            | string    | int                    | []int                      | uint       | map[int]uint     |
| 1          | Monkey D.Luffy | 1         | 101#102                | 5                          | 4$1        |
| 2          | Roronoa Zoro   | 1         | 201#202                | 5                          | 5$6        |

#### 🎁 SharedId整合表格示例（ResourceRadio）

对于包含SharedId字段的表格，多行数据会被整合为一个数据结构：

```
| A           | B                 | C                 | D                               | E                                 |
| ----------- | ----------------- | ----------------- | ------------------------------- | --------------------------------- |
| table_radio | SharedId_Id       | SharedSubId_SubId | Shared_Name                     | ItemPrizes                        |
| SharedId_Id | SharedSubId_SubId | Shared_Name       | MergedMap_Type#ItemPrizes_Items | MergedMap_Type#RadioPrizes_Radios |
| SharedId    | SubId             | Name              | Items                           | Radios                            |
|             |                   |                   |                                 |                                   |
| int         | int               | string            | map[int]uint                    | map[int]uint                      |
| 1           | 1                 | Woody Treasure    | 1$100#5$1                       | 1$#2$1                            |
| 1           | 2                 |                   | 2$100                           |                                   |
| 1           | 3                 |                   |                                 |                                   |
```

**整合结果**：相同SharedId_Id=1的三行会被整合为一个ResourceRadio数据结构：
- `Shared_Name` = "Woody Treasure"（选择第一个非空值）
- `MergedMapItemPrizes` = {1:100, 5:1, 2:100}（合并所有map）
- `MergedMapRadioPrizes` = {1:*, 2:1}（合并所有map）
```

#### 📋 各行说明：

- **第1行 (`table_base`)**：表格类型标识，第一列为`table_base`，后续列为字段说明
- **第2行 (`name`)**：字段内部名称和关联关系定义
- **第3行 (`proto`)**：下发给客户端的 Protocol Buffer字段名称定义（可选）
- **第4行 (`condition`)**：字段条件或验证规则（可选）
- **第5行 (`type`)**：字段数据类型定义
- **第6行开始**：实际的配置数据

#### ⚠️ 重要说明：

上述表格结构是Roma框架真实使用的配置格式，比传统的Excel配置表更加复杂但功能更强大：

- **多层元数据**：通过name、proto、condition、type四行定义完整的字段信息
- **自动关联**：通过`Joined#`和`JoinedList#`实现表格间的自动关联
- **自动整合**：通过`MergedMap_`、`MergedList_`、`MergedListNonNil_`实现相同SharedId的行数据的分散配置与自动整合
- **类型安全**：通过`Type#`实现复杂数据结构的自动转换
- **Protocol Buffer支持**：通过proto行支持gRPC接口生成

### 🔑 KV类型表格结构

```
| A        | B          | C                | D        | ...                     |
| -------- | ---------- | ---------------- | -------- | ----------------------- |
| KV       | Constant   |                  |          | # A1: 表格类型标识      |
| -------  | ---------- | ---------------- | -------- | ----                    |
| 字段名   | 类型       | 说明             | 验证     | ... # 第2行：字段元数据 |
| MaxLevel | int        | 最大等级         | >0       | ... # 字段定义          |
| -------  | ---------- | ---------------- | -------- | ----                    |
| 100      |            |                  |          | ... # 第3行：字段值     |
```

### 🎯 支持的数据类型

| 类型           | 说明           | Excel格式                  | JSON输出            |
| -------------- | -------------- | -------------------------- | ------------------- |
| `int`          | 整数           | `123`                      | `123`               |
| `uint`         | 无符号整数     | `456`                      | `456`               |
| `float`        | 浮点数         | `3.14`                     | `3.14`              |
| `string`       | 字符串         | `Monkey D.Luffy`           | `"Monkey D.Luffy"`  |
| `bool`         | 布尔值         | `true` / `false`           | `true` / `false`    |
| `[]int`        | 整数数组       | `101#102#103`              | `[101,102,103]`     |
| `[]string`     | 字符串数组     | `火#水#土`                 | `["火","水","土"]`  |
| `map[int]int`  | 整数映射       | `1$100#2$200`              | `{"1":100,"2":200}` |
| `map[int]uint` | 整数无符号映射 | `4$1#5$6`                  | `{"4":1,"5":6}`     |
| `formula`      | 公式字段       | `{level}*100+{quality}*50` | 生成计算方法        |

#### 🔧 数据格式规则：

- **数组分隔符**：使用 `#` 分隔数组元素，如 `101#102#103`
- **映射分隔符**：使用 `$` 分隔键值对，使用 `#` 分隔多个键值对，如 `key1$value1#key2$value2`
- **字符串**：直接填写，无需引号
- **空值**：留空单元格表示默认值或null

## 🔗 关系映射规则

通过在`name`行定义关联关系，工具会自动生成表格间的关联代码：

### 📌 字段命名和关联规则：

#### 🔑 主键字段规则

| 字段类型     | 命名规则            | 说明                             | 示例                |
| ------------ | ------------------- | -------------------------------- | ------------------- |
| **唯一主键** | `Id`                | 表格的唯一标识符，必须命名为Id   | `Id`                |
| **共享主键** | `SharedId_Id`       | 相同值的行会被整合为一个数据结构 | `SharedId_Id`       |
| **共享子键** | `SharedSubId_SubId` | 相同SharedId组内的子唯一标识     | `SharedSubId_SubId` |

| **共享字段** | `Shared_字段名`     | 在相同SharedId中选第一个非空值   | `Shared_Name`       |

#### 📋 共享主键整合机制

当表格包含`SharedId_Id`字段时，工具会将相同SharedId值的多行数据整合为一个数据结构：

- **整合原理**：相同`SharedId_Id`值的行会被合并为一个配置对象
- **字段处理**：
  - **共享字段**（`Shared_*`）：取第一个非空值作为整合后的字段值
  - **整合字段**（`MergedMap_*`、`MergedList_*`）：按规则整合为单一字段
  - **普通字段**：保留每行数据，组成`SubData`列表字段
- **必需配置**：必须包含`SharedSubId_子主键`字段用于标识子数据行

### 🏗️ 字段类型规则

#### 🔗 数据结构生成类型

| 类型规则                 | 说明                                   | 示例                          | 生成效果                  |
| ------------------------ | -------------------------------------- | ----------------------------- | ------------------------- |
| `Type#结构名_字段名`     | 将字段自动生成为指定的配置数据结构     | `Type#Costs_Cost`             | 生成Costs结构体           |
| `TypeList#结构名_字段名` | 将字段自动生成为指定配置数据结构的列表 | `TypeList#RadioPrizes_Prizes` | 生成RadioPrizes结构体列表 |

#### 🔗 表格关联类型

| 关联格式                 | 说明       | 示例                         | 生成效果                                     |
| ------------------------ | ---------- | ---------------------------- | -------------------------------------------- |
| `Joined#表名_字段名`     | 一对一关联 | `Joined#HeroLevel_Level`     | 关联到HeroLevel表，通过Level字段查找         |
| `JoinedList#表名_字段名` | 一对多关联 | `JoinedList#HeroSkill_Skill` | 关联到HeroSkill表，通过Skill数组查找多个记录 |

### 📦 数据整合规则

#### 🔄 整合字段语法

整合字段采用**三段式**语法结构：`整合规则_类型规则_字段名`

- **第一段**：整合规则（如何合并多行数据）
- **第二段**：类型规则（如何构造数据结构）  
- **第三段**：字段名（目标字段名称）

示例：`MergedMap_Type#ItemPrizes_Items` 表示将多行的Items字段整合为Map，然后构造为ItemPrizes类型结构。

#### 🔀 整合规则详解

| 整合规则            | 处理方式                                                   | 适用字段类型  | 示例                                       |
| ------------------- | ---------------------------------------------------------- | ------------- | ------------------------------------------ |
| `MergedMap_`        | 将相同SharedId的所有行中的map字段合并为一个map             | 必须为map类型 | `MergedMap_Type#ItemPrizes_Items`          |
| `MergedList_`       | 将相同SharedId的所有行中的字段值收集为列表，自动过滤空值   | 任意类型      | `MergedList_Type#GroupWeights_GroupWeight` |
| `MergedListNonNil_` | 将相同SharedId的所有行中的字段值收集为列表，空值填充为零值 | 任意类型      | `MergedListNonNil_Type#RadioPrizes_Radios` |


#### 🏗️ 生成的代码结构：

##### 🎮 简单表格结构（HeroBase示例）

```go
// 基于Hero配置表生成的英雄数据结构
type HeroBaseDataGen struct {
    *hero_base.BaseDataBaseGen
    
    LevelData     *HeroLevelData    // 对应 Joined#HeroLevel_Level
    SkillDataList []*HeroSkillData  // 对应 JoinedList#HeroSkill_Skill  
    CostCosts     *Costs           // 对应 Type#Costs_Cost
}

func (d *HeroBaseDataGen) build() {
    // 自动构建一对一关联：通过Level字段查找HeroLevel表
    d.LevelData = GetHeroLevelData(d.Level)
    
    // 自动构建一对多关联：通过Skill数组查找多个HeroSkill记录
    for _, id := range d.Skill {
        d.SkillDataList = append(d.SkillDataList, GetHeroSkillData(id))
    }
    
    // 自动进行类型转换：将Cost映射转换为Costs结构体
    if v, err := TryNewCosts(d.Cost); err != nil {
        panic(errors.WithMessagef(err, "File:%s Id=%d", d.Table(), d.Id()))
    } else {
        d.CostCosts = v
    }
}
```

##### 🎁 共享主键整合结构（ResourceRadio示例）

```go
// 基于SharedId整合的资源随机奖励数据结构
type ResourceRadioDataGen struct {
    *resource_radio.RadioDataBaseGen
    
    // 共享字段：从相同SharedId组中选择第一个非空值
    SharedId_Id  int64   // 共享主键
    Shared_Name  string  // 整合后的名称
    
    // 整合字段：将相同SharedId的多行数据按规则整合
    MergedMapItemPrizes  map[int64]uint64      // MergedMap_Type#ItemPrizes_Items
    MergedMapRadioPrizes map[int64]uint64      // MergedMap_Type#RadioPrizes_Radios
    MergedListGroupItems []*GroupWeight       // MergedList_Type#GroupWeights_GroupItems
    
    // 子数据列表：保存非整合字段的原始多行数据
    SubData []*ResourceRadioSubData           // 包含SharedSubId和其他普通字段
}

// 子数据结构：保存每行的原始数据
type ResourceRadioSubData struct {
    SharedSubId_Id int64             // 子数据唯一标识
    ItemType       uint64            // 普通字段，每行保留原值
    Weight         int64             // 普通字段，每行保留原值
    // ... 其他非整合字段
}

func (d *ResourceRadioDataGen) build() {
    // 1. 整合共享字段：选择第一个非空值
    d.Shared_Name = getFirstNonEmptyValue(d.SharedId_Id, "Name")
    
    // 2. 整合Map字段：合并所有相同SharedId的map数据
    d.MergedMapItemPrizes = mergeMapsForSharedId(d.SharedId_Id, "ItemPrizes")
    d.MergedMapRadioPrizes = mergeMapsForSharedId(d.SharedId_Id, "RadioPrizes")
    
    // 3. 整合List字段：收集并构造为结构体列表
    if groupWeights, err := buildGroupWeights(d.SharedId_Id); err != nil {
        panic(errors.WithMessagef(err, "SharedId=%d", d.SharedId_Id))
    } else {
        d.MergedListGroupItems = groupWeights
    }
    
    // 4. 构建子数据列表：保存每行的普通字段数据
    d.SubData = buildSubDataList(d.SharedId_Id)
}
```

### 🎯 字段命名规则

#### 📝 基础关联字段

| 字段类型     | 命名规则             | 示例                      | 说明                 |
| ------------ | -------------------- | ------------------------- | -------------------- |
| 关联数据字段 | `{原字段名}Data`     | `Level` → `LevelData`     | 一对一关联的数据对象 |
| 关联列表字段 | `{原字段名}DataList` | `Skill` → `SkillDataList` | 一对多关联的数据列表 |
| 类型转换字段 | `{原字段名}{类型名}` | `Cost` → `CostCosts`      | 类型转换后的结构体   |

#### 🔗 共享主键字段

| 字段类型   | 命名规则               | 示例                | 说明                     |
| ---------- | ---------------------- | ------------------- | ------------------------ |
| 共享主键   | `SharedId_{主键}`          | `SharedId_Id`       | 用于标识需要整合的数据组 |
| 共享子键   | `SharedSubId_{子主键}` | `SharedSubId_Level` | 子数据中的唯一标识       |
| 共享数据   | `Shared_{字段名}`      | `Shared_Name`       | 整合后的共享字段值       |
| 子数据列表 | `SubData`              | 固定命名            | 包含所有子数据行的列表   |

#### 📦 整合字段命名

| 整合类型     | 命名转换规则                       | 示例                                                                       |
| ------------ | ---------------------------------- | -------------------------------------------------------------------------- |
| Map整合      | `MergedMap{类型名}{字段名}`        | `MergedMap_Type#ItemPrizes_Items` → `MergedMapItemPrizes`                  |
| List整合     | `MergedList{类型名}{字段名}`       | `MergedList_Type#GroupWeights_GroupWeight` → `MergedListGroupItems`        |
| 非空List整合 | `MergedListNonNil{类型名}{字段名}` | `MergedListNonNil_Type#RadioPrizes_Radios` → `MergedListNonNilRadioPrizes` |

#### 🏗️ 通用转换规则

- **下划线转驼峰**：`item_prizes` → `ItemPrizes`
- **类型信息提取**：`Type#StructName_Field` → `StructName`
- **前缀处理**：去除`MergedMap_`、`MergedList_`等前缀
- **字段名组合**：按`{整合类型}{结构名}{字段名}`格式命名

## 🚀 使用指南

### 📦 环境准备

确保你在Roma项目的根目录下操作：

```bash
# 克隆Roma主项目
git clone https://github.com/go-pantheon/roma.git
cd roma

# 构建必要的工具
make tools
```

### ⚡ 快速开始

#### 1️⃣ 生成所有代码和数据

```bash
# 一键生成所有数据文件和代码
make gen-all-data
```

#### 2️⃣ 分步骤生成

```bash
# 1. 生成JSON数据文件
make gen-data-json

# 2. 生成基础Go代码
make gen-data-base

# 3. 生成增强业务代码
make gen-datas
```

### 🔍 生成文件说明

#### JSON数据文件 (`gen/gamedata/json/`)

```json
// HeroBase.json - 英雄基础数据
[
  {
    "ID": 1,
    "Name": "Monkey D.Luffy", 
    "Level": 1,
    "Skill": [101, 102],
    "QualityInt": 5,
    "Cost": {"4": 1}
  },
  {
    "ID": 2,
    "Name": "Roronoa Zoro",
    "Level": 1, 
    "Skill": [201, 202],
    "QualityInt": 5,
    "Cost": {"5": 6}
  }
]
```

#### 基础代码 (`gen/gamedata/base/`)

```go
// hero/hero_base_gen.go - 基础数据结构
type BaseDataBaseGen struct {
    ID         int64              `json:"ID"`
    Name       string             `json:"Name"`
    Level      int64              `json:"Level"`
    Skill      []int64            `json:"Skill"`
    QualityInt uint64             `json:"QualityInt"`
    Cost       map[string]uint64  `json:"Cost"`
}
```

#### 增强代码 (`gamedata/`)

```go
// hero_base_gen.go - 增强业务逻辑
type HeroBaseDataGen struct {
    *hero_base.BaseDataBaseGen
    
    LevelData     *HeroLevelData    // 关联等级数据
    SkillDataList []*HeroSkillData  // 关联技能列表
    CostCosts     *Costs           // 解析消耗配置
}

func (d *HeroBaseDataGen) build() {
    // 自动构建关联关系
    d.LevelData = GetHeroLevelData(d.Level)
    
    for _, id := range d.Skill {
        d.SkillDataList = append(d.SkillDataList, GetHeroSkillData(id))
    }
    
    if v, err := TryNewCosts(d.Cost); err != nil {
        panic(errors.WithMessagef(err, "File:%s Id=%d", d.Table(), d.Id()))
    } else {
        d.CostCosts = v
    }
}
```

#### 扩展代码 (`gamedata/*.go`)

```go
// hero_base.go - 手动扩展的业务逻辑
package gamedata

type HeroBaseData struct {
    *HeroBaseDataGen
}

func (d *HeroBaseData) init() error {
    // 在这里添加自定义的初始化逻辑
    return nil
}

// 可以添加自定义方法
func (d *HeroBaseData) GetTotalPower() int64 {
    // 计算英雄总战力
    power := d.LevelData.Power
    for _, skill := range d.SkillDataList {
        power += skill.Power
    }
    return power
}
```

### 📝 在代码中使用配置数据

```go
package main

import (
    "github.com/go-pantheon/roma/gamedata"
)

func main() {
    // 加载所有配置数据
    if err := gamedata.Load(); err != nil {
        panic(err)
    }
    
    // 获取英雄数据
    heroData := gamedata.GetHeroBaseData(1)
    if heroData != nil {
        fmt.Printf("英雄名称: %s\n", heroData.Name)
        fmt.Printf("英雄等级: %d\n", heroData.LevelData.Level)
        fmt.Printf("技能数量: %d\n", len(heroData.SkillDataList))
    }
    
    // 获取所有英雄列表
    allHeroes := gamedata.GetHeroBaseDataList()
    fmt.Printf("总共有 %d 个英雄\n", len(allHeroes))
}
```

## 📋 示例配置说明

### 🦸‍♂️ 英雄配置 (`Hero/hero.xlsx`)

| 表格     | 说明                                   |
| -------- | -------------------------------------- |
| Base     | 英雄基础属性（ID、名称、初始等级等）   |
| Level    | 英雄等级配置（等级、经验、属性加成等） |
| Skill    | 技能配置（技能ID、名称、效果等）       |
| Constant | 英雄模块常量配置                       |

### 🎒 资源配置 (`Resource/item.xlsx`)

| 表格     | 说明                                   |
| -------- | -------------------------------------- |
| Item     | 道具基础信息（ID、名称、类型、品质等） |
| Pack     | 礼包配置（礼包ID、包含道具列表等）     |
| Radio    | 随机奖励配置（概率权重、奖励内容等）   |
| Constant | 资源模块常量配置                       |

### 🔋 属性配置 (`Property/Attribute.xlsx`)

| 表格      | 说明                                 |
| --------- | ------------------------------------ |
| Attribute | 属性定义（属性ID、名称、计算公式等） |
| Formula   | 公式配置（公式ID、计算表达式等）     |

### 💰 充值配置 (`Recharge/Recharge.xlsx`)

| 表格    | 说明                             |
| ------- | -------------------------------- |
| Product | 充值产品（产品ID、价格、奖励等） |

## 🛠️ 高级特性

### 📐 公式字段

支持在Excel中定义数学公式，自动生成计算逻辑：

```excel
# 在Excel中定义公式字段
字段名: Power
类型: formula
公式: {level} * 100 + {quality} * 50
```

生成的代码会包含对应的计算方法：

```go
func (d *HeroBaseData) GetPowerFormula() int64 {
    return d.Level*100 + d.QualityInt*50
}
```

### 🔗 自动关联

工具会根据字段名称自动建立表格间的关联关系：

- `Level` 字段自动关联 `HeroLevel` 表
- `Skill` 数组字段自动关联 `HeroSkill` 表
- `Cost` 映射字段自动解析为 `Costs` 结构

### ✅ 数据验证

支持在Excel中定义验证规则：

```excel
字段名: Level
类型: int
验证: >0 && <=100  # 等级必须在1-100之间
```

## 🚀 扩展开发

### 添加新配置表

1. 在 `exceldata/excel/` 目录下创建新的Excel文件
2. 按照规则定义表格结构
3. 运行 `make gen-all-data` 重新生成代码
4. 在 `gamedata/` 目录下创建对应的扩展文件添加业务逻辑

### 自定义业务逻辑

在生成的 `*_gen.go` 文件同目录下创建同名的 `.go` 文件（不带_gen后缀），添加自定义方法：

```go
// 文件: gamedata/hero_base.go
package gamedata

type HeroBaseData struct {
    *HeroBaseDataGen
}

// 添加自定义方法
func (d *HeroBaseData) CanLevelUp() bool {
    return d.Level < 100
}

func (d *HeroBaseData) GetNextLevelExp() int64 {
    if nextLevel := gamedata.GetHeroLevelData(d.Level + 1); nextLevel != nil {
        return nextLevel.RequiredExp
    }
    return 0
}
```

## 🤝 贡献指南

我们欢迎社区贡献！请通过以下方式参与：

- 提交 [Issues](https://github.com/go-pantheon/roma-exceldata/issues) 报告问题或建议
- 提交 [Pull Requests](https://github.com/go-pantheon/roma-exceldata/pulls) 贡献代码
- 完善文档和示例

## 📄 许可证

本项目基于 [MIT License](https://github.com/go-pantheon/roma-exceldata/blob/main/LICENSE) 开源协议。

---

<div align="center">
  <p>✨ <strong>Roma Excel Data</strong> - 让游戏配置管理更简单高效 ✨</p>
  <p>🏛️ <em>go-pantheon 生态系统的一部分</em> 🏛️</p>
</div>
