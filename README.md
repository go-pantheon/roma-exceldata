<div align="center">
  <h1> 📊 Roma Excel Data</h1>
  <p><em>Game Configuration Table Demo Project - Excel Configuration File Example for go-pantheon Ecosystem</em></p>
</div>

<p align="center">
  <a href="README.md">English</a> | <a href="README-zh.md">中文</a>
</p>

---

## 🎯 Project Overview

**Roma Excel Data** is an Excel configuration table demonstration project for the [roma](https://github.com/go-pantheon/roma) game service framework, showcasing how to manage game data configuration using Excel files. The project uses the **vulcan** code generation tool to automatically convert Excel configuration tables into JSON data files and Go code, enabling efficient management and access of configuration data.

## About go-pantheon Ecosystem

**go-pantheon** is an out-of-the-box game server framework that provides high-performance, high-availability game server cluster solutions based on microservice architecture. Roma Excel Data serves as a configuration table project, acting as a game configuration data source, collaborating with Roma and other core services to form a complete game service ecosystem:

- **Roma**: Game core logic service
- **Janus**: Gateway service, responsible for client connection handling and request forwarding
- **Lares**: Account service, responsible for user authentication and account management
- **Senate**: Backend management service, providing operational management interfaces

## 🏗️ Core Features

- ✅ **Multiple Table Types**: Supports 2D tables (Table) and key-value tables (KV)
- ✅ **Rich Data Types**: Supports various data formats including int, float, string, bool, array, map, etc.
- ✅ **Relational Configuration**: Supports one-to-many, many-to-one, and many-to-many relationships between data tables
- ✅ **Data Validation**: Built-in configuration data validation rules to ensure data correctness
- ✅ **Formula Calculation**: Supports general mathematical formulas and custom field generation types
- ✅ **Incremental Generation**: Supports enhanced code generation with business logic extension capabilities

## 🔧 Tool Chain Architecture

### Vulcan Code Generation Tool

Vulcan is the core code generation tool of the Roma framework, containing three main components:

#### 1. 📄 JSON Generator (`gen-data-json`)
```bash
# Convert Excel files to JSON data files
vulcan/app/gamedata/cmd/json
```
- **Input**: Excel files in the `exceldata/excel/` directory
- **Output**: JSON files in the `gen/gamedata/json/` directory
- **Function**: Parse Excel tables and generate structured JSON data files

#### 2. 🏗️ Base Code Generator (`gen-data-base`)
```bash
# Generate Go base code for parsing JSON files
vulcan/app/gamedata/cmd/base
```
- **Input**: Metadata and structure information from Excel files
- **Output**: Go code files in the `gen/gamedata/base/` directory
- **Function**: Generate data structure definitions and JSON parsing logic

#### 3. 🎮 Data Enhancement Code Generator (`gen-datas`)
```bash
# Generate enhanced Go code with business logic
vulcan/app/gamedata/cmd/data
```
- **Input**: Excel files and base code
- **Output**: `*_gen.go` files in the `gamedata/` directory
- **Function**: Generate enhanced code with relationship mapping, data validation, and business logic

## 📁 Project Structure Overview

```
roma-exceldata/
├── excel/                     # Excel configuration files directory
│   ├── Hero/                  # Hero module configuration
│   │   └── hero.xlsx         # Hero data table
│   ├── Property/              # Property module configuration
│   │   └── Attribute.xlsx    # Attributes and formula configuration
│   ├── Recharge/              # Recharge module configuration
│   │   └── Recharge.xlsx     # Recharge product configuration
│   └── Resource/              # Resource module configuration
│       └── item.xlsx         # Items and gift pack configuration
│
├── gen/gamedata/              # Generated code directory
│   ├── json/                  # JSON data files
│   │   ├── HeroBase.json     # Hero base data
│   │   ├── ResourceItem.json # Item data
│   │   └── ...
│   └── base/                  # Base Go code
│       ├── hero/             # Hero module code
│       ├── resource/         # Resource module code
│       └── loader_gen.go     # Data loader
│
└── gamedata/                  # Enhanced business code directory
    ├── hero_base_gen.go      # Hero data enhancement code
    ├── hero_base.go          # Hero data extension code
    ├── resource_item_gen.go  # Item data enhancement code
    ├── resource_item.go      # Item data extension code
    └── loader_gen.go         # Data loader manager
```

## 📋 Excel Configuration Rules

### 🏷️ Table Type Identifiers

Cell A1 of Excel tables is used to identify table types:

- **`table_{name}`**: 2D data table, e.g., `table_base`
- **`kv_{name}`**: Key-value configuration table, e.g., `kv_constant`

### 📊 Table Type Structure

Table type tables contain the following key rows:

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

#### 🎁 SharedId Integration Table Example (ResourceRadio)

For tables containing SharedId fields, multiple rows of data will be integrated into a single data structure:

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

**Integration Result**: Three rows with the same SharedId_Id=1 will be integrated into one ResourceRadio data structure:
- `Shared_Name` = "Woody Treasure" (select the first non-empty value)
- `MergedMapItemPrizes` = {1:100, 5:1, 2:100} (merge all maps)
- `MergedMapRadioPrizes` = {1:*, 2:1} (merge all maps)
```

#### 📋 Row Descriptions:

- **Row 1 (`table_base`)**: Table type identifier, first column is `table_base`, subsequent columns are field descriptions
- **Row 2 (`name`)**: Field internal names and relationship definitions
- **Row 3 (`proto`)**: Protocol Buffer field name definitions sent to clients (optional)
- **Row 4 (`condition`)**: Field conditions or validation rules (optional)
- **Row 5 (`type`)**: Field data type definitions
- **Row 6 onwards**: Actual configuration data

#### ⚠️ Important Notes:

The above table structure is the actual configuration format used by the Roma framework, which is more complex than traditional Excel configuration tables but more powerful:

- **Multi-layer Metadata**: Complete field information is defined through name, proto, condition, and type rows
- **Automatic Association**: Automatic table association through `Joined#` and `JoinedList#`
- **Automatic Integration**: Automatic distributed configuration and integration of row data with the same SharedId through `MergedMap_`, `MergedList_`, `MergedListNonNil_`
- **Type Safety**: Automatic conversion of complex data structures through `Type#`
- **Protocol Buffer Support**: gRPC interface generation support through proto rows

### 🔑 KV Type Table Structure

```
| A        | B          | C                | D          | ...                         |
| -------- | ---------- | ---------------- | ---------- | --------------------------- |
| KV       | Constant   |                  |            | # A1: Table type ID         |
| -------  | ---------- | ---------------- | --------   | ----                        |
| Field    | Type       | Description      | Validation | ... # Row 2: Field metadata |
| MaxLevel | int        | Max Level        | >0         | ... # Field definition      |
| -------  | ---------- | ---------------- | --------   | ----                        |
| 100      |            |                  |            | ... # Row 3: Field value    |
```

### 🎯 Supported Data Types

| Type           | Description          | Excel Format               | JSON Output                 |
| -------------- | -------------------- | -------------------------- | --------------------------- |
| `int`          | Integer              | `123`                      | `123`                       |
| `uint`         | Unsigned integer     | `456`                      | `456`                       |
| `float`        | Floating point       | `3.14`                     | `3.14`                      |
| `string`       | String               | `Monkey D.Luffy`           | `"Monkey D.Luffy"`          |
| `bool`         | Boolean              | `true` / `false`           | `true` / `false`            |
| `[]int`        | Integer array        | `101#102#103`              | `[101,102,103]`             |
| `[]string`     | String array         | `Fire#Water#Earth`         | `["Fire","Water","Earth"]`  |
| `map[int]int`  | Integer mapping      | `1$100#2$200`              | `{"1":100,"2":200}`         |
| `map[int]uint` | Integer uint mapping | `4$1#5$6`                  | `{"4":1,"5":6}`             |
| `formula`      | Formula field        | `{level}*100+{quality}*50` | Generate calculation method |

#### 🔧 Data Format Rules:

- **Array Separator**: Use `#` to separate array elements, e.g., `101#102#103`
- **Map Separator**: Use `$` to separate key-value pairs, use `#` to separate multiple key-value pairs, e.g., `key1$value1#key2$value2`
- **String**: Fill directly without quotes
- **Empty Values**: Empty cells represent default values or null

## 🔗 Relationship Mapping Rules

Relationship code between tables is automatically generated by defining associations in the `name` row:

### 📌 Field Naming and Association Rules:

#### 🔑 Primary Key Field Rules

| Field Type         | Naming Rule         | Description                                                     | Example             |
| ------------------ | ------------------- | --------------------------------------------------------------- | ------------------- |
| **Unique Key**     | `Id`                | Unique identifier for table, must be named Id                   | `Id`                |
| **Shared Key**     | `SharedId_Id`       | Rows with same value will be integrated into one data structure | `SharedId_Id`       |
| **Shared Sub Key** | `SharedSubId_SubId` | Sub unique identifier within same SharedId group                | `SharedSubId_SubId` |

| **Shared Field** | `Shared_FieldName`  | Select first non-empty value in same SharedId | `Shared_Name`       |

#### 📋 SharedId Integration Mechanism

When a table contains `SharedId_Id` fields, the tool will integrate multiple rows of data with the same SharedId value into one data structure:

- **Integration Principle**: Rows with the same `SharedId_Id` value are merged into one configuration object
- **Field Processing**:
  - **Shared Fields** (`Shared_*`): Take the first non-empty value as the field value after integration
  - **Integration Fields** (`MergedMap_*`, `MergedList_*`): Integrate into single fields according to rules
  - **Regular Fields**: Preserve each row's data, forming `SubData` list field
- **Required Configuration**: Must include `SharedSubId_SubKey` field to identify sub-data rows

### 🏗️ Field Type Rules

#### 🔗 Data Structure Generation Types

| Type Rule                   | Description                                                                    | Example                       | Generated Effect                 |
| --------------------------- | ------------------------------------------------------------------------------ | ----------------------------- | -------------------------------- |
| `Type#StructName_Field`     | Automatically generate field as specified configuration data structure         | `Type#Costs_Cost`             | Generate Costs struct            |
| `TypeList#StructName_Field` | Automatically generate field as list of specified configuration data structure | `TypeList#RadioPrizes_Prizes` | Generate RadioPrizes struct list |

#### 🔗 Table Association Types

| Association Format           | Description             | Example                      | Generated Effect                                                     |
| ---------------------------- | ----------------------- | ---------------------------- | -------------------------------------------------------------------- |
| `Joined#TableName_Field`     | One-to-one association  | `Joined#HeroLevel_Level`     | Associate to HeroLevel table, search by Level field                  |
| `JoinedList#TableName_Field` | One-to-many association | `JoinedList#HeroSkill_Skill` | Associate to HeroSkill table, search multiple records by Skill array |

### 📦 Data Integration Rules

#### 🔄 Integration Field Syntax

Integration fields use **three-part** syntax structure: `IntegrationRule_TypeRule_FieldName`

- **Part 1**: Integration rule (how to merge multi-row data)
- **Part 2**: Type rule (how to construct data structure)
- **Part 3**: Field name (target field name)

Example: `MergedMap_Type#ItemPrizes_Items` means integrate Items fields from multiple rows into Map, then construct as ItemPrizes type structure.

#### 🔀 Integration Rules Details

| Integration Rule    | Processing Method                                                                                   | Applicable Field Types | Example                                    |
| ------------------- | --------------------------------------------------------------------------------------------------- | ---------------------- | ------------------------------------------ |
| `MergedMap_`        | Merge map fields from all rows with same SharedId into one map                                      | Must be map type       | `MergedMap_Type#ItemPrizes_Items`          |
| `MergedList_`       | Collect field values from all rows with same SharedId into list, automatically filter empty values  | Any type               | `MergedList_Type#GroupWeights_GroupWeight` |
| `MergedListNonNil_` | Collect field values from all rows with same SharedId into list, fill empty values with zero values | Any type               | `MergedListNonNil_Type#RadioPrizes_Radios` |


#### 🏗️ Generated Code Structure:

##### 🎮 Simple Table Structure (HeroBase Example)

```go
// Hero data structure generated based on Hero configuration table
type HeroBaseDataGen struct {
    *hero_base.BaseDataBaseGen

    LevelData     *HeroLevelData    // Corresponds to Joined#HeroLevel_Level
    SkillDataList []*HeroSkillData  // Corresponds to JoinedList#HeroSkill_Skill
    CostCosts     *Costs           // Corresponds to Type#Costs_Cost
}

func (d *HeroBaseDataGen) build() {
    // Automatically build one-to-one association: find HeroLevel table by Level field
    d.LevelData = GetHeroLevelData(d.Level)

    // Automatically build one-to-many association: find multiple HeroSkill records by Skill array
    for _, id := range d.Skill {
        d.SkillDataList = append(d.SkillDataList, GetHeroSkillData(id))
    }

    // Automatically perform type conversion: convert Cost mapping to Costs struct
    if v, err := TryNewCosts(d.Cost); err != nil {
        panic(errors.WithMessagef(err, "File:%s Id=%d", d.Table(), d.Id()))
    } else {
        d.CostCosts = v
    }
}
```

##### 🎁 SharedId Integration Structure (ResourceRadio Example)

```go
// Resource random reward data structure based on SharedId integration
type ResourceRadioDataGen struct {
    *resource_radio.RadioDataBaseGen

    // Shared fields: select first non-empty value from same SharedId group
    SharedId_Id  int64   // Shared primary key
    Shared_Name  string  // Integrated name

    // Integration fields: integrate multi-row data with same SharedId according to rules
    MergedMapItemPrizes  map[int64]uint64      // MergedMap_Type#ItemPrizes_Items
    MergedMapRadioPrizes map[int64]uint64      // MergedMap_Type#RadioPrizes_Radios
    MergedListGroupItems []*GroupWeight       // MergedList_Type#GroupWeights_GroupItems

    // Sub-data list: save original multi-row data of non-integration fields
    SubData []*ResourceRadioSubData           // Contains SharedSubId and other regular fields
}

// Sub-data structure: save original data of each row
type ResourceRadioSubData struct {
    SharedSubId_Id int64             // Sub-data unique identifier
    ItemType       uint64            // Regular field, preserve original value per row
    Weight         int64             // Regular field, preserve original value per row
    // ... other non-integration fields
}

func (d *ResourceRadioDataGen) build() {
    // 1. Integrate shared fields: select first non-empty value
    d.Shared_Name = getFirstNonEmptyValue(d.SharedId_Id, "Name")

    // 2. Integrate Map fields: merge all map data with same SharedId
    d.MergedMapItemPrizes = mergeMapsForSharedId(d.SharedId_Id, "ItemPrizes")
    d.MergedMapRadioPrizes = mergeMapsForSharedId(d.SharedId_Id, "RadioPrizes")

    // 3. Integrate List fields: collect and construct as struct list
    if groupWeights, err := buildGroupWeights(d.SharedId_Id); err != nil {
        panic(errors.WithMessagef(err, "SharedId=%d", d.SharedId_Id))
    } else {
        d.MergedListGroupItems = groupWeights
    }

    // 4. Build sub-data list: save regular field data of each row
    d.SubData = buildSubDataList(d.SharedId_Id)
}
```

### 🎯 Field Naming Rules

#### 📝 Basic Association Fields

| Field Type             | Naming Rule                 | Example                   | Description                        |
| ---------------------- | --------------------------- | ------------------------- | ---------------------------------- |
| Association data field | `{OriginalField}Data`       | `Level` → `LevelData`     | One-to-one association data object |
| Association list field | `{OriginalField}DataList`   | `Skill` → `SkillDataList` | One-to-many association data list  |
| Type conversion field  | `{OriginalField}{TypeName}` | `Cost` → `CostCosts`      | Type-converted struct              |

#### 🔗 SharedId Fields

| Field Type         | Naming Rule             | Example             | Description                                   |
| ------------------ | ----------------------- | ------------------- | --------------------------------------------- |
| Shared primary key | `SharedId_{PrimaryKey}` | `SharedId_Id`       | Used to identify data groups to be integrated |
| Shared sub key     | `SharedSubId_{SubKey}`  | `SharedSubId_Level` | Unique identifier in sub-data                 |
| Shared data        | `Shared_{FieldName}`    | `Shared_Name`       | Shared field value after integration          |
| Sub-data list      | `SubData`               | Fixed naming        | List containing all sub-data rows             |

#### 📦 Integration Field Naming

| Integration Type         | Naming Conversion Rule                  | Example                                                                    |
| ------------------------ | --------------------------------------- | -------------------------------------------------------------------------- |
| Map integration          | `MergedMap{TypeName}{FieldName}`        | `MergedMap_Type#ItemPrizes_Items` → `MergedMapItemPrizes`                  |
| List integration         | `MergedList{TypeName}{FieldName}`       | `MergedList_Type#GroupWeights_GroupWeight` → `MergedListGroupItems`        |
| Non-nil list integration | `MergedListNonNil{TypeName}{FieldName}` | `MergedListNonNil_Type#RadioPrizes_Radios` → `MergedListNonNilRadioPrizes` |

#### 🏗️ General Conversion Rules

- **Underscore to CamelCase**: `item_prizes` → `ItemPrizes`
- **Type Information Extraction**: `Type#StructName_Field` → `StructName`
- **Prefix Processing**: Remove prefixes like `MergedMap_`, `MergedList_`
- **Field Name Combination**: Name according to `{IntegrationType}{StructName}{FieldName}` format

## 🚀 Usage Guide

### 📦 Environment Setup

Make sure you're operating in the root directory of the Roma project:

```bash
# Clone Roma main project
git clone https://github.com/go-pantheon/roma.git
cd roma

# Build necessary tools
make tools
```

### ⚡ Quick Start

#### 1️⃣ Generate All Code and Data

```bash
# One-click generation of all data files and code
make gen-all-data
```

#### 2️⃣ Step-by-step Generation

```bash
# 1. Generate JSON data files
make gen-data-json

# 2. Generate base Go code
make gen-data-base

# 3. Generate enhanced business code
make gen-datas
```

### 🔍 Generated Files Description

#### JSON Data Files (`gen/gamedata/json/`)

```json
// HeroBase.json - Hero base data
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

#### Base Code (`gen/gamedata/base/`)

```go
// hero/hero_base_gen.go - Base data structure
type BaseDataBaseGen struct {
    ID         int64              `json:"ID"`
    Name       string             `json:"Name"`
    Level      int64              `json:"Level"`
    Skill      []int64            `json:"Skill"`
    QualityInt uint64             `json:"QualityInt"`
    Cost       map[string]uint64  `json:"Cost"`
}
```

#### Enhanced Code (`gamedata/`)

```go
// hero_base_gen.go - Enhanced business logic
type HeroBaseDataGen struct {
    *hero_base.BaseDataBaseGen

    LevelData     *HeroLevelData    // Association level data
    SkillDataList []*HeroSkillData  // Association skill list
    CostCosts     *Costs           // Parse cost configuration
}

func (d *HeroBaseDataGen) build() {
    // Automatically build associations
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

#### Extension Code (`gamedata/*.go`)

```go
// hero_base.go - Manually extended business logic
package gamedata

type HeroBaseData struct {
    *HeroBaseDataGen
}

func (d *HeroBaseData) init() error {
    // Add custom initialization logic here
    return nil
}

// Can add custom methods
func (d *HeroBaseData) GetTotalPower() int64 {
    // Calculate hero total power
    power := d.LevelData.Power
    for _, skill := range d.SkillDataList {
        power += skill.Power
    }
    return power
}
```

### 📝 Using Configuration Data in Code

```go
package main

import (
    "github.com/go-pantheon/roma/gamedata"
)

func main() {
    // Load all configuration data
    if err := gamedata.Load(); err != nil {
        panic(err)
    }

    // Get hero data
    heroData := gamedata.GetHeroBaseData(1)
    if heroData != nil {
        fmt.Printf("Hero Name: %s\n", heroData.Name)
        fmt.Printf("Hero Level: %d\n", heroData.LevelData.Level)
        fmt.Printf("Skill Count: %d\n", len(heroData.SkillDataList))
    }

    // Get all hero list
    allHeroes := gamedata.GetHeroBaseDataList()
    fmt.Printf("Total %d heroes\n", len(allHeroes))
}
```

## 📋 Example Configuration Description

### 🦸‍♂️ Hero Configuration (`Hero/hero.xlsx`)

| Table    | Description                                                           |
| -------- | --------------------------------------------------------------------- |
| Base     | Hero base attributes (ID, name, initial level, etc.)                  |
| Level    | Hero level configuration (level, experience, attribute bonuses, etc.) |
| Skill    | Skill configuration (skill ID, name, effects, etc.)                   |
| Constant | Hero module constant configuration                                    |

### 🎒 Resource Configuration (`Resource/item.xlsx`)

| Table    | Description                                                             |
| -------- | ----------------------------------------------------------------------- |
| Item     | Item base information (ID, name, type, quality, etc.)                   |
| Pack     | Gift pack configuration (pack ID, contained item list, etc.)            |
| Radio    | Random reward configuration (probability weights, reward content, etc.) |
| Constant | Resource module constant configuration                                  |

### 🔋 Property Configuration (`Property/Attribute.xlsx`)

| Table     | Description                                                           |
| --------- | --------------------------------------------------------------------- |
| Attribute | Attribute definition (attribute ID, name, calculation formulas, etc.) |
| Formula   | Formula configuration (formula ID, calculation expressions, etc.)     |

### 💰 Recharge Configuration (`Recharge/Recharge.xlsx`)

| Table   | Description                                          |
| ------- | ---------------------------------------------------- |
| Product | Recharge products (product ID, price, rewards, etc.) |

## 🛠️ Advanced Features

### 📐 Formula Fields

Support defining mathematical formulas in Excel and automatically generate calculation logic:

```excel
# Define formula field in Excel
Field Name: Power
Type: formula
Formula: {level} * 100 + {quality} * 50
```

Generated code will contain corresponding calculation methods:

```go
func (d *HeroBaseData) GetPowerFormula() int64 {
    return d.Level*100 + d.QualityInt*50
}
```

### 🔗 Automatic Association

The tool automatically establishes associations between tables based on field names:

- `Level` field automatically associates with `HeroLevel` table
- `Skill` array field automatically associates with `HeroSkill` table
- `Cost` mapping field automatically parses to `Costs` structure

### ✅ Data Validation

Support defining validation rules in Excel:

```excel
Field Name: Level
Type: int
Validation: >0 && <=100  # Level must be between 1-100
```

## 🚀 Extension Development

### Adding New Configuration Tables

1. Create new Excel files in the `exceldata/excel/` directory
2. Define table structure according to rules
3. Run `make gen-all-data` to regenerate code
4. Create corresponding extension files in the `gamedata/` directory to add business logic

### Custom Business Logic

Create files with the same name (without _gen suffix) in the same directory as generated `*_gen.go` files, add custom methods:

```go
// File: gamedata/hero_base.go
package gamedata

type HeroBaseData struct {
    *HeroBaseDataGen
}

// Add custom methods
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

## 🤝 Contributing

We welcome community contributions! Please participate through the following ways:

- Submit [Issues](https://github.com/go-pantheon/roma-exceldata/issues) to report problems or suggestions
- Submit [Pull Requests](https://github.com/go-pantheon/roma-exceldata/pulls) to contribute code
- Improve documentation and examples

## 📄 License

This project is licensed under the [MIT License](https://github.com/go-pantheon/roma-exceldata/blob/main/LICENSE).

---

## Development checks

Run `python3 -B tools/check.py quick` from the repository root. See [check prerequisites and commands](docs/conventions.md) and [repository layout](docs/architecture.md).

After preparing the tools, run `python3 -B tools/quality.py install` once per checkout to install the hooks.

<div align="center">
  <p>✨ <strong>Roma Excel Data</strong> - Making game configuration management simpler and more efficient ✨</p>
  <p>🏛️ <em>Part of the go-pantheon ecosystem</em> 🏛️</p>
</div>
