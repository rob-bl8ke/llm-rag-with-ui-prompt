# Initial Requirements

Your team has received an informal requirement to build a game. The requirements are written in a paragraph-structured, conversational style. 

## Initial Informal Requirements
I’ve been thinking about creating a fun, fast-paced multiplayer action-adventure game that two people can play together either on the same screen or online.

When the game starts, both players should be able to jump straight into the action without complicated setup, and, once inside the game world, they need to move their characters freely in any direction and explore the environment.

I want them to be able to fight enemies or each other, with simple controls for attacking and defending so the combat feels exciting but not too hard to learn.

At any time during play, the players should be able to open an in-game menu. From this menu they can choose to improve their characters by buying upgrades that make them faster, stronger, or give them special abilities, and once purchased these upgrades should be ready to use immediately.

They should also be able to check their inventory to see what items they have, use items when needed, drop things they no longer want, or read a short description of each item to know what it does. Another part of the menu should let them buy items from a shop using in-game currency, so they can spend their coins and get their purchases right away.

Every time they buy something, the game should update their inventory and the amount of money they have left. The whole experience should feel smooth, quick to start, and easy for both casual players and those looking for a bit more depth.


## Informal Structured Business Requirements Description

From this request, a business analyst has refined the request by conversing with the requester and analyzing the initial requirements. Here is the resulting informal, but structured version.

## 1. Vision
We want to create a fun, competitive, and easy-to-learn **multiplayer action-adventure game** that can be played by two people either on the same device or over the network. The game should give players the freedom to explore, fight, manage their resources, and improve their characters over time.

## 2. Target Audience
Casual and semi-serious gamers who enjoy fast-paced action with light RPG elements, item collection, and strategy.

## 3. Core Gameplay Experience
When players start the game, they should immediately be able to:
- Enter the **main game world** together.
- **Move** their characters in any direction using simple controls.
- **Engage in combat** with enemies or each other by attacking or defending.
- **Pause or open menus** during gameplay to check stats, manage items, make purchases, or upgrade abilities.

## 4. Player Actions and Systems

### 4.1 Starting and Playing
- A **start screen** where both players join the session.
- Once the game starts, it runs in **real time** until players choose to end it.

### 4.2 Movement
- Players can **move freely** in the game world.
- Movement should be smooth and responsive.
- The game should support diagonal and cardinal direction movement.

### 4.3 Combat
- Players can **attack enemies** or other players.
- Players can **defend** to block or reduce incoming damage.
- Combat actions should be simple enough for casual play but have depth for strategic decisions.

### 4.4 Menus and Navigation
- Players should be able to **access a menu system** at any time during gameplay.
- From the menu, players can:
  - **Upgrade** their abilities or stats.
  - **View and manage inventory** (use, drop, or inspect items).
  - **Purchase** items from in-game shops.

### 4.5 Upgrades
- Players can purchase upgrades to improve speed, strength, defense, or special skills.
- After purchase, upgrades should be immediately usable in gameplay.

### 4.6 Inventory Management
- Players can **use items** (e.g., potions, buffs).
- Players can **drop items** to free space or share.
- Players can **view item info** for a short description or stats.

### 4.7 Purchasing and In-Game Economy
- A **purchasing system** where players can:
  - Spend in-game currency on items or upgrades.
  - Receive purchased goods immediately.
- All purchasing actions should update inventory and currency balances.


# Use Case Requirements

These use cases have been derived from the requirements above. They've been fleshed out and restructured as a set of technical requirements.

## System Overview
This system represents a multiplayer game in which players can move, engage in combat, manage inventory, make purchases, and upgrade abilities. Two main player roles (Player 1 and Player 2) participate in gameplay, which encompasses movement, combat, menu interactions, and resource management. The system supports in-game economic transactions, upgrades, and strategic item use.

## Actors
- **Player 1** — Primary game participant.
- **Player 2** — Secondary or opposing player; may also be an ally in multiplayer mode.

## Use Cases

### Start Game
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Game application installed and launched.  
**Main Flow:**
1. Player initiates game start from main menu.
2. Game environment and player entities are loaded.
3. Gameplay session begins.
**Postconditions:** Players are placed in active gameplay state.


### Gameplay
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Game started successfully.  
**Main Flow:** Central container use case encompassing all core actions (movement, combat, menu access).  
**Postconditions:** Ongoing until players exit or game ends.

### Movement
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Gameplay in progress.  
**Main Flow:**
1. Player chooses a direction.
2. Game updates player position.
**Postconditions:** Player location updated.


### Move
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Movement mode active.  
**Main Flow:** Player moves in given direction as per controls.  
**Postconditions:** Position changed in game world.

### Combat
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Gameplay in progress, enemy or opposing player within range.  
**Main Flow:** Engage in either attack or defend actions.  
**Postconditions:** Health or resources of involved parties updated.

### Attack
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Combat initiated.  
**Main Flow:** Player executes offensive move against opponent.  
**Postconditions:** Damage applied to target.

### Defend
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Combat initiated.  
**Main Flow:** Player blocks or mitigates incoming attack.  
**Postconditions:** Reduced or nullified damage.

### Access Menus
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Gameplay in progress.  
**Main Flow:** Player opens game menu to access upgrades, inventory, or purchasing options.  
**Postconditions:** Player navigates to chosen submenu.

### Upgrades
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Menu accessed, sufficient resources available.  
**Main Flow:** Player selects upgrades to improve abilities.  
**Postconditions:** Player stats or abilities enhanced.

### Purchase
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Upgrade menu accessed, purchasing option chosen.  
**Main Flow:** Player initiates purchase of upgrades.  
**Postconditions:** Item or ability added to player assets.

### Utilize
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Upgrade acquired.  
**Main Flow:** Player applies upgrade during gameplay.  
**Postconditions:** Enhanced gameplay capability active.

### Inventory
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Menu accessed.  
**Main Flow:** Player views available items.  
**Postconditions:** Player may choose to use, drop, or get info about items.

### Use Item
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Inventory opened.  
**Main Flow:** Player selects and uses an item.  
**Postconditions:** Item effect applied; inventory updated.

### Drop Item
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Inventory opened.  
**Main Flow:** Player discards an item.  
**Postconditions:** Item removed from inventory.

### Info
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Inventory opened.  
**Main Flow:** Player requests short description of an item.  
**Postconditions:** Item description displayed.

### Purchasing
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Menu accessed.  
**Main Flow:** Player engages in economic transaction—spending and receiving in-game currency/items.  
**Postconditions:** Inventory and currency updated.

### Spend
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Purchasing process started.  
**Main Flow:** Player spends in-game currency.  
**Postconditions:** Currency deducted.

### Receive
**Primary Actor(s):** Player 1, Player 2  
**Preconditions:** Purchasing process started.  
**Main Flow:** Player receives purchased item or currency from transaction.  
**Postconditions:** Asset added to inventory.

## Traceability Table

This table ensure thats all the valid parts of the requirments are mapped to the use cases identified and that no requirements are lost during the transition to use cases.

| Business Requirement         | Technical Use Case(s)                | UML Representation                                   |
| ---------------------------- | ------------------------------------ | ---------------------------------------------------- |
| Players start a game session | Start Game, Gameplay                 | `(Start)`, `(Gameplay)`                              |
| Players move freely          | Movement, Move                       | `(Movement)`, `(Move)`                               |
| Players attack               | Combat, Attack                       | `(Combat)`, `(Attack)`                               |
| Players defend               | Combat, Defend                       | `(Combat)`, `(Defend)`                               |
| Players access menus         | Access Menus                         | `(Access Menus)`                                     |
| Players upgrade abilities    | Upgrades, Purchase, Utilize          | `(Upgrades)`, `(Purchase)`, `(Utilize)`              |
| Players manage inventory     | Inventory, Use Item, Drop Item, Info | `(Inventory)`, `(Use Item)`, `(Drop Item)`, `(Info)` |
| Players buy items            | Purchasing, Spend, Receive           | `(Purchasing)`, `(Spend)`, `(Receive)`               |


## Relationships

Use case relationships define how the uses cases relate to each other.

- **Start** includes **Gameplay**.  
- **Gameplay** includes **Movement**, **Combat**, **Access Menus**.  
- **Movement** includes **Move**.  
- **Combat** includes **Attack** and **Defend**.  
- **Menus** includes **Upgrades**, **Inventory**, **Purchasing**.  
- **Upgrades** includes **Purchase** and **Utilize**.  
- **Inventory** includes **Use Item**, **Drop Item**, **Info**.  
- **Purchasing** includes **Spend** and **Receive**.  
- **Purchase** is linked to **Purchasing**.

# Mapping to a Graphical Model (PlantUML)

### Purpose of the Diagram
The use case diagram:
- Visualizes actors and their relationships with use cases.
- Groups related use cases into logical packages (e.g., Combat, Inventory).
- Shows how functionality decomposes from higher-level use cases to detailed actions.

### PlantUML Notation Elements
- **Actors:** Declared with `actor "Name" as Alias`.
- **Use Cases:** Declared with `(Name)` or `usecase (Name) as Alias`.
- **Associations:** `-->` from actor to use case.
- **Include relationships:** `.> (Target) : <<include>>`.
- **Packages/Rectangles:** Grouping related use cases visually.
- **Notes:** `note top of ...` or `note right of ...` to annotate elements.

### Example Final PlantUML Script
```
@startuml
skinparam packageStyle rect

' --- Actors ---
actor "Player 1" as P1
actor "Player 2" as P2
'Optional specialization
P2 <|-- P1

' --- Core flow ---
P1 --> (Start)
P2 --> (Start)
(Start) --> (Gameplay)

(Gameplay) .> (Movement) : <<include>>
(Gameplay) .> (Combat) : <<include>>
(Gameplay) .> (Menus) : <<include>>

(Movement) .> (Move) : <<include>>
note top of (Move): Player moves in a given direction

' --- Combat ---
package "Combat" {
  (Attack)
  (Defend)
  (Combat) .> (Attack) : <<include>>
  (Combat) .> (Defend) : <<include>>
}

' --- Menus ---
usecase (Access Menus) as Menus

package "Upgrades" {
  (Purchase)
  (Utilize)
  (Upgrades) .> (Purchase) : <<include>>
  (Upgrades) .> (Utilize) : <<include>>
}

package "Inventory" {
  (Use Item)
  (Drop Item)
  (Info)
  (Inventory) .> (Use Item) : <<include>>
  (Inventory) .> (Drop Item) : <<include>>
  (Inventory) .> (Info) : <<include>>
  note right of (Info): Short description of item
}

package "Purchasing" {
  (Spend)
  (Receive)
  (Purchasing) .> (Spend) : <<include>>
  (Purchasing) .> (Receive) : <<include>>
}

Menus --> (Upgrades)
Menus --> (Inventory)
Menus --> (Purchasing)
(Purchase) .> (Purchasing) : <<include>>
@enduml
```

This diagram is correct syntactically, but it does not look very good, having a visual structure that is not very pleasing on the eye. Let's try and improve it.



# Achieving a visually pleasing PlantUML Use Case Diagram

The current use case PlantUML script looks like this.

```
@startuml
skinparam packageStyle rect

' --- Actors ---
actor "Player 1" as P1
actor "Player 2" as P2

'Optional specialization
P2 <|-- P1

' --- Core flow ---
P1 --> (Start)
P2 --> (Start)
(Start) --> (Gameplay)

(Gameplay) .> (Movement) : <<include>>
(Gameplay) .> (Combat) : <<include>>
(Gameplay) .> (Menus) : <<include>>

(Movement) .> (Move) : <<include>>
note top of (Move): Player moves in a given direction

' --- Combat ---
package "Combat" {
  (Attack)
  (Defend)
  (Combat) .> (Attack) : <<include>>
  (Combat) .> (Defend) : <<include>>
}

' --- Menus ---
usecase (Access Menus) as Menus

package "Upgrades" {
  (Purchase)
  (Utilize)
  (Upgrades) .> (Purchase) : <<include>>
  (Upgrades) .> (Utilize) : <<include>>
}

package "Inventory" {
  (Use Item)
  (Drop Item)
  (Info)
  (Inventory) .> (Use Item) : <<include>>
  (Inventory) .> (Drop Item) : <<include>>
  (Inventory) .> (Info) : <<include>>
  note right of (Info): Short description of item
}

package "Purchasing" {
  (Spend)
  (Receive)
  (Purchasing) .> (Spend) : <<include>>
  (Purchasing) .> (Receive) : <<include>>
}

Menus --> (Upgrades)
Menus --> (Inventory)
Menus --> (Purchasing)
(Purchase) .> (Purchasing) : <<include>>
@enduml
```

By following a checklist and taking some actions, the script is improved to this final script.


```
@startuml GameSystemUseCases
title Game System — Use Case Overview

' Layout and styling
left to right direction
skinparam shadowing false
skinparam packageStyle rect
skinparam usecaseBorderColor #444
skinparam usecaseBackgroundColor #f9f9f9
skinparam packageBorderColor #888
skinparam packageBackgroundColor #F3F6FA
skinparam ArrowColor #555

' --- Actors ---
actor "Player 1" as P1
actor "Player 2" as P2
' P2 specializes Player 1
P1 <|-- P2  

' --- Core use cases ---
usecase "Start" as UC_Start
usecase "Gameplay" as UC_Gameplay
usecase "Movement" as UC_Movement
usecase "Move" as UC_Move
usecase "Access Menus" as UC_Menus

P1 --> UC_Start
P2 --> UC_Start
UC_Start --> UC_Gameplay

UC_Gameplay .> UC_Movement : <<include>>
UC_Gameplay .> UC_Menus : <<include>>

UC_Movement .> UC_Move : <<include>>
note top of UC_Move
  Player moves in a given direction
end note

' --- Combat ---
package "Combat" {
  usecase "Combat" as UC_Combat
  usecase "Attack" as UC_Attack
  usecase "Defend" as UC_Defend

  UC_Combat .> UC_Attack : <<include>>
  UC_Combat .> UC_Defend : <<include>>
}

UC_Gameplay .> UC_Combat : <<include>>

' --- Menus and sub-features ---
package "Menus" {
  package "Upgrades" {
    usecase "Upgrades" as UC_Upgrades
    usecase "Purchase" as UC_Purchase
    usecase "Utilize" as UC_Utilize

    UC_Upgrades .> UC_Purchase : <<include>>
    UC_Upgrades .> UC_Utilize : <<include>>
  }

  package "Inventory" {
    usecase "Inventory" as UC_Inventory
    usecase "Use Item" as UC_UseItem
    usecase "Drop Item" as UC_DropItem
    usecase "Info" as UC_Info

    UC_Inventory .> UC_UseItem : <<include>>
    UC_Inventory .> UC_DropItem : <<include>>
    UC_Inventory .> UC_Info : <<include>>
    note right of UC_Info
      Short description of item
    end note
  }

  package "Purchasing" {
    usecase "Purchasing" as UC_Purchasing
    usecase "Spend" as UC_Spend
    usecase "Receive" as UC_Receive

    UC_Purchasing .> UC_Spend : <<include>>
    UC_Purchasing .> UC_Receive : <<include>>
  }
}

' High-level menu navigation
UC_Menus --> UC_Upgrades
UC_Menus --> UC_Inventory
UC_Menus --> UC_Purchasing
UC_Purchase .> UC_Purchasing : <<include>>

@enduml
```

The original script has been reshaped into the cleaner, more readable diagram. Think of it as a repeatable mini-playbook you can use on any messy PlantUML use-case sketch. This has been achieved by following the steps below.

## 1) Normalize the diagram “metadata”

**Goal:** make the file standalone, discoverable, and render consistently.

* **Add a named header and title** so exported images and multi-diagram files are easier to manage:

  ```
  @startuml GameSystemUseCases
  title Game System — Use Case Overview
  ```
* **Remove Markdown fences** (`…`) so the file is a valid `.plantuml` on its own.

Why this helps: named diagrams export with predictable filenames; titles give context when sharing screenshots.

## 2) Establish a clear layout & a light visual theme

**Goal:** make the reading path obvious, reduce visual noise, keep contrast gentle.

* **Force a horizontal flow** so actors → core → details read naturally:

  ```
  left to right direction
  ```
* **Apply subtle styling**—flat, soft colors, legible borders:

  ```
  skinparam shadowing false
  skinparam packageStyle rect
  skinparam usecaseBorderColor #444
  skinparam usecaseBackgroundColor #f9f9f9
  skinparam packageBorderColor #888
  skinparam packageBackgroundColor #F3F6FA
  skinparam ArrowColor #555
  ```

Why this helps: default top-down layouts often stack too tall and bury details; soft contrast focuses attention on structure, not decoration.

## 3) Make actors explicit and fix specialization intent

**Goal:** keep actor semantics clear at a glance.

* Keep both actors:

  ```
  actor "Player 1" as P1
  actor "Player 2" as P2
  ```
* **Align generalization arrow with intent** (“P2 specializes Player 1”):

  ```
  ' P2 specializes Player 1
  P1 <|-- P2
  ```

Why this helps: the original line contradicted the intent comment. Fixing the arrow avoids misreading the hierarchy.

## 4) Declare top-level use cases explicitly with aliases

**Goal:** remove implicit nodes and make references unambiguous.

* Replace implicit `(Name)` nodes with **explicit** declarations and **consistent aliases**:

  ```
  usecase "Start" as UC_Start
  usecase "Gameplay" as UC_Gameplay
  usecase "Movement" as UC_Movement
  usecase "Move" as UC_Move
  usecase "Access Menus" as UC_Menus
  ```
* Connect actors and the main flow:

  ```
  P1 --> UC_Start
  P2 --> UC_Start
  UC_Start --> UC_Gameplay
  UC_Gameplay .> UC_Movement : <<include>>
  UC_Gameplay .> UC_Menus : <<include>>
  UC_Movement .> UC_Move : <<include>>
  ```

Why this helps: consistent `UC_*` aliases eliminate typos and make future refactors safe (change the label, keep the alias).

## 5) Group related features into packages (and introduce missing parents)

**Goal:** show conceptual grouping and keep edges short and readable.

### Combat

* The original referenced a `(Combat)` parent without declaring it; declare it explicitly and group:

  ```
  package "Combat" {
    usecase "Combat" as UC_Combat
    usecase "Attack" as UC_Attack
    usecase "Defend" as UC_Defend
    UC_Combat .> UC_Attack : <<include>>
    UC_Combat .> UC_Defend : <<include>>
  }
  UC_Gameplay .> UC_Combat : <<include>>
  ```

### Menus (as a container)

* Put all menu-driven features **inside** a `Menus` package, keeping navigation short and readable:

  ```
  package "Menus" {
    ...
  }
  ```

### Upgrades, Inventory, Purchasing (as sub-packages)

* Nest subdomains to mirror the IA (information architecture):

  ```
  package "Menus" {
    package "Upgrades" {
      usecase "Upgrades" as UC_Upgrades
      usecase "Purchase" as UC_Purchase
      usecase "Utilize" as UC_Utilize
      UC_Upgrades .> UC_Purchase : <<include>>
      UC_Upgrades .> UC_Utilize : <<include>>
    }

    package "Inventory" {
      usecase "Inventory" as UC_Inventory
      usecase "Use Item" as UC_UseItem
      usecase "Drop Item" as UC_DropItem
      usecase "Info" as UC_Info
      UC_Inventory .> UC_UseItem : <<include>>
      UC_Inventory .> UC_DropItem : <<include>>
      UC_Inventory .> UC_Info : <<include>>
      note right of UC_Info
        Short description of item
      end note
    }

    package "Purchasing" {
      usecase "Purchasing" as UC_Purchasing
      usecase "Spend" as UC_Spend
      usecase "Receive" as UC_Receive
      UC_Purchasing .> UC_Spend : <<include>>
      UC_Purchasing .> UC_Receive : <<include>>
    }
  }
  ```

Why this helps: nesting aligns the drawing with the mental model (Menus contains Upgrades/Inventory/Purchasing). It also shortens edges and reduces crossings.

## 6) Route the high-level menu navigation

**Goal:** show how “Access Menus” fans out to menu domains without clutter.

* Keep the top-level fan-out **outside** the nested packages block for readability:

  ```
  UC_Menus --> UC_Upgrades
  UC_Menus --> UC_Inventory
  UC_Menus --> UC_Purchasing
  UC_Purchase .> UC_Purchasing : <<include>>
  ```

Why this helps: it separates “navigational” edges from “include” relationships inside packages, so the viewer reads structure first, details second.

## 7) Keep semantics identical (includes, notes), just clearer

**Goal:** preserve behavior while clarifying wording/placement.

* **Includes** remain `<<include>>` (no `<<extend>>` introduced).
* **Notes** kept and positioned near their targets:

  ```
  note top of UC_Move
    Player moves in a given direction
  end note
  ```
* All original relationships are still present; only their **placement** and **naming** changed.

Why this helps: reviewers can trust the refactor—visual clarity without functional drift.

## 8) Sanity-check for clashes and crossings

**Goal:** small nudges prevent edge spaghetti.

* After grouping, verify the left-to-right flow produces minimal line crossings. If needed, add tiny, local adjustments later (e.g., moving a package block above/below, or reorganizing declarations) rather than styling hacks.

Tip: In PlantUML, declaration order lightly hints layout; declare from left to right, top to bottom.


## 9) Final polish checklist (quick re-use)

Use this whenever you tidy a use-case diagram:

* [x] No Markdown fences in the `.plantuml` file
* [x] `@startuml <Name>` + `title` present
* [x] `left to right direction` set
* [x] Flat styling: `shadowing false`, soft borders/backgrounds
* [x] **Every** use case explicitly declared with `usecase "…" as UC_*`
* [x] Logical packages reflect the IA; parents explicitly declared
* [x] Actor generalization arrows match intent
* [x] Notes placed on targets; text concise
* [x] High-level navigation edges separated from internal includes
* [x] Semantics unchanged (no accidental include/extend flips)


### Tiny before/after examples (diff-style)

**Implicit → explicit use case**

Before
```
- (Combat) .> (Attack) : <<include>>
```
After
```
+ usecase "Combat" as UC_Combat
+ usecase "Attack" as UC_Attack
+ UC_Combat .> UC_Attack : <<include>>
```

**Ambiguous actor generalization → clarified**

Before
```
- P2 <|-- P1
```
After (note that comments in PlantUML must always be on their own line).
```
+ 'P2 specializes Player 1
+ P1 <|-- P2
```

**Scattered menu bits → nested packages with clear navigation**

Before
```
- Menus --> (Upgrades)
- Menus --> (Inventory)
- Menus --> (Purchasing)
```

After
```
+ package "Menus" { ... Upgrades ... Inventory ... Purchasing ... }
+ UC_Menus --> UC_Upgrades
+ UC_Menus --> UC_Inventory
+ UC_Menus --> UC_Purchasing
```

Follow these steps in order and you’ll consistently turn rough, vertically stacked sketches into clean, horizontally flowing diagrams that communicate structure in seconds.
