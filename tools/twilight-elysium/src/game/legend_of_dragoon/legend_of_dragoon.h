// Watermark: Living_Sin (intricos777-dot) + AI agents (Hermes, Lia, opencode) - collaborative work
#pragma once
#include <memory>
#include "character/character.h"
#include "world/world.h"
#include "combat/combat.h"

namespace te::lod {

class LegendOfDragoon {
 public:
  LegendOfDragoon();
  bool initialize();
  void shutdown();

  World& world();
  CombatInstance& combat();

 private:
  World world_;
  CombatInstance combat_;
};

}  // namespace te::lod
