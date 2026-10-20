// Watermark: Living_Sin (intricos777-dot) + AI agents (Hermes, Lia, opencode) - collaborative work
#include "menu.h"

namespace te::lod {

void MenuSystem::open(MenuScreen screen) { current_ = screen; }
MenuScreen MenuSystem::current() const noexcept { return current_; }
void MenuSystem::update() {}

}  // namespace te::lod
