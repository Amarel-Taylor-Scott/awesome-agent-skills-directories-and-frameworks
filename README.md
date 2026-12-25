# Agent skills: directories and frameworks

163 repositories of agent skills, read file by file on 2026-12-25: 26,772 skill files, 16,313 different skills once copies are folded. Every number on this page is counted from the files by the programs in `tools/`. Nothing here is rated by opinion, and nothing was run.

A skill is a folder with a `SKILL.md`: written steps that an assistant follows for one kind of job, sometimes with programs beside it.

## What is in this repository

| Path | What it is |
|---|---|
| `data/repositories.jsonl` | One line a repository: stars, licence, skill files, how many skills are first seen there, how many bring programs, how many have lines to look at, its main subjects |
| `data/skills.jsonl` | One line for each different skill: name, home, licence, size, programs, subjects, in how many collections it stands |
| `by_subject/` | One page a subject, the skills of the most starred repositories first |
| `skills/` | Our own skills: `find-a-skill` and `check-a-skill-before-use` |
| `tools/look_at.py` | Shows the lines of a skill that a person should read before using it |
| `tools/find.py` | Finds a skill by words in the data |
| `tools/` | The programs that made the data: clone, list, fold copies, sort by subject, write these pages |

## By subject

| Subject | Different skills | Repositories | Bring programs | Open licence | With lines to look at |
|---|---:|---:|---:|---:|---:|
| [code](by_subject/code.md) | 1,921 | 73 | 320 | 1,645 | 198 |
| [other](by_subject/other.md) | 1,899 | 73 | 298 | 1,613 | 157 |
| [office and automation](by_subject/office-and-automation.md) | 1,523 | 52 | 232 | 692 | 74 |
| [AI and agents](by_subject/ai-and-agents.md) | 1,447 | 74 | 364 | 1,281 | 242 |
| [design and interfaces](by_subject/design-and-interfaces.md) | 1,190 | 78 | 256 | 1,031 | 30 |
| [research and science](by_subject/research-and-science.md) | 1,067 | 58 | 231 | 490 | 53 |
| [cloud and operations](by_subject/cloud-and-operations.md) | 965 | 38 | 316 | 919 | 156 |
| [security](by_subject/security.md) | 936 | 39 | 474 | 890 | 207 |
| [writing and documents](by_subject/writing-and-documents.md) | 888 | 75 | 222 | 707 | 62 |
| [marketing and sales](by_subject/marketing-and-sales.md) | 710 | 46 | 147 | 601 | 59 |
| [3D and games](by_subject/3d-and-games.md) | 697 | 35 | 191 | 662 | 18 |
| [video](by_subject/video.md) | 607 | 48 | 211 | 521 | 96 |
| [data and analysis](by_subject/data-and-analysis.md) | 516 | 58 | 136 | 418 | 28 |
| [trading and finance](by_subject/trading-and-finance.md) | 461 | 38 | 184 | 407 | 65 |
| [product and business](by_subject/product-and-business.md) | 411 | 35 | 89 | 346 | 31 |
| [images](by_subject/images.md) | 380 | 44 | 161 | 317 | 51 |
| [audio and music](by_subject/audio-and-music.md) | 264 | 41 | 80 | 220 | 54 |
| [motion and animation](by_subject/motion-and-animation.md) | 230 | 31 | 55 | 201 | 9 |
| [learning](by_subject/learning.md) | 201 | 40 | 53 | 168 | 4 |

A subject is given by words in a skill's own name and description (the rules are in `tools/classify.py`). "other" means that no rule fitted.

## The repositories

Sorted by how many skills are first seen there. "First seen here" counts a skill for the smallest collection that holds its text: an author's own repository is small, a collection of other people's skills is large.

| Repository | Stars | Licence | Skill files | First seen here | Bring programs | With lines to look at | Mostly about |
|---|---:|---|---:|---:|---:|---:|---|
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 54,871 | MIT | 12,450 | 3,941 | 244 | 321 | other, code, AI and agents |
| [LeoYeAI/agent-master-skills](https://github.com/LeoYeAI/agent-master-skills) | 2,283 | MIT | 3,467 | 2,689 | 923 | 630 | AI and agents, code, other |
| [brycewang-stanford/Auto-Empirical-Research-Skills](https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills) | 5,691 | none stated | 1,260 | 1,216 | 52 | 63 | research and science, other, writing and documents |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 327,836 | MIT | 1,143 | 879 | 25 | 52 | code, other, AI and agents |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 82,184 | none stated | 864 | 850 | 4 | 1 | office and automation, code, marketing and sales |
| [mukul975/Anthropic-Cybersecurity-Skills](https://github.com/mukul975/Anthropic-Cybersecurity-Skills) | 38,110 | Apache-2.0 | 818 | 818 | 818 | 215 | security, cloud and operations, code |
| [NVIDIA/skills](https://github.com/NVIDIA/skills) | 4,609 | Apache-2.0 | 739 | 584 | 209 | 65 | other, AI and agents, code |
| [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | 31,609 | MIT | 466 | 438 | 277 | 13 | other, AI and agents, code |
| [MengTo/Skills](https://github.com/MengTo/Skills) | 13,867 | MIT | 310 | 310 | 111 | 2 | 3D and games, design and interfaces, motion and animation |
| [anbeime/skill](https://github.com/anbeime/skill) | 10,737 | none stated | 492 | 301 | 101 | 23 | video, images, 3D and games |
| [google/skills](https://github.com/google/skills) | 27,337 | Apache-2.0 | 251 | 244 | 66 | 23 | cloud and operations, code, AI and agents |
| [foryourhealth111-pixel/Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills) | 3,889 | Apache-2.0 | 258 | 224 | 95 | 12 | research and science, code, writing and documents |
| [microsoft/skills](https://github.com/microsoft/skills) | 3,369 | MIT | 214 | 213 | 37 | 6 | cloud and operations, code, AI and agents |
| [scenario-labs/skills](https://github.com/scenario-labs/skills) | 6,065 | MIT | 207 | 206 | 128 | 1 | 3D and games, video, motion and animation |
| [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 61,638 | MIT | 176 | 176 | 121 | 7 | research and science, code, data and analysis |
| [deanpeters/Product-Manager-Skills](https://github.com/deanpeters/Product-Manager-Skills) | 8,463 | none stated | 235 | 152 | 2 | 0 | other, research and science, marketing and sales |
| [internet-court/internet-court-skill](https://github.com/internet-court/internet-court-skill) | 7,385 | none stated | 127 | 127 | 20 | 36 | code, AI and agents, other |
| [wondelai/skills](https://github.com/wondelai/skills) | 3,862 | MIT | 202 | 120 | 0 | 0 | design and interfaces, code, product and business |
| [aaron-he-zhu/aaron-marketing-skills](https://github.com/aaron-he-zhu/aaron-marketing-skills) | 3,304 | Apache-2.0 | 120 | 120 | 0 | 1 | marketing and sales, design and interfaces, other |
| [browser-act/skills](https://github.com/browser-act/skills) | 6,479 | MIT | 103 | 102 | 96 | 14 | office and automation, marketing and sales, video |
| [tradermonty/claude-trading-skills](https://github.com/tradermonty/claude-trading-skills) | 11,251 | MIT | 199 | 100 | 87 | 0 | trading and finance, data and analysis, research and science |
| [trailofbits/skills](https://github.com/trailofbits/skills) | 9,137 | CC-BY-SA-4.0 | 100 | 100 | 25 | 8 | security, code, other |
| [dotnet/skills](https://github.com/dotnet/skills) | 6,629 | MIT | 98 | 98 | 5 | 2 | code, other, design and interfaces |
| [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs) | 15,438 | MIT | 96 | 96 | 1 | 9 | AI and agents, other, research and science |
| [arjun988/blender-skills](https://github.com/arjun988/blender-skills) | 9,377 | MIT | 190 | 95 | 0 | 0 | 3D and games, motion and animation, video |
| [tech-leads-club/agent-skills](https://github.com/tech-leads-club/agent-skills) | 7,311 | none stated | 97 | 93 | 23 | 2 | design and interfaces, code, product and business |
| [zhaoxuya520/reverse-skill](https://github.com/zhaoxuya520/reverse-skill) | 46,764 | MIT | 89 | 89 | 8 | 7 | security, AI and agents, office and automation |
| [OpenSenseNova/SenseNova-Skills](https://github.com/OpenSenseNova/SenseNova-Skills) | 6,144 | MIT | 86 | 86 | 25 | 0 | data and analysis, writing and documents, images |
| [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | 17,797 | Apache-2.0 | 83 | 83 | 12 | 0 | 3D and games, design and interfaces, research and science |
| [garrytan/gstack](https://github.com/garrytan/gstack) | 145,646 | MIT | 74 | 74 | 13 | 10 | other, code, design and interfaces |
| [phuryn/pm-skills](https://github.com/phuryn/pm-skills) | 28,949 | MIT | 72 | 72 | 0 | 0 | product and business, other, code |
| [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills) | 12,794 | MIT | 71 | 71 | 0 | 2 | code, cloud and operations, design and interfaces |
| [bergside/awesome-design-skills](https://github.com/bergside/awesome-design-skills) | 4,168 | MIT | 67 | 67 | 0 | 0 | design and interfaces, other, 3D and games |
| [Ryze-AI-Adgent/marketing-engineering-skills](https://github.com/Ryze-AI-Adgent/marketing-engineering-skills) | 10,189 | none stated | 54 | 54 | 2 | 0 | marketing and sales, design and interfaces, code |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 68,269 | MIT | 53 | 53 | 4 | 2 | marketing and sales, office and automation, 3D and games |
| [samber/cc-skills-golang](https://github.com/samber/cc-skills-golang) | 4,204 | MIT | 46 | 46 | 1 | 0 | code, design and interfaces, security |
| [openai/skills](https://github.com/openai/skills) | 30,761 | none stated | 44 | 44 | 21 | 3 | design and interfaces, writing and documents, office and automation |
| [mrgoonie/claudekit-skills](https://github.com/mrgoonie/claudekit-skills) | 2,263 | none stated | 45 | 44 | 21 | 7 | other, code, design and interfaces |
| [appeeky/aso-skills](https://github.com/appeeky/aso-skills) | 2,455 | MIT | 40 | 40 | 0 | 0 | data and analysis, product and business, marketing and sales |
| [mattpocock/skills](https://github.com/mattpocock/skills) | 356,801 | MIT | 39 | 39 | 3 | 1 | other, writing and documents, code |
| [vinvcn/mattpocock-skills-zh-CN](https://github.com/vinvcn/mattpocock-skills-zh-CN) | 6,883 | MIT | 39 | 39 | 3 | 1 | other, code, writing and documents |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | 30,530 | Apache-2.0 | 34 | 34 | 13 | 1 | other, code, cloud and operations |
| [Illyism/seo-skills](https://github.com/Illyism/seo-skills) | 2,691 | MIT | 32 | 32 | 0 | 1 | marketing and sales, research and science, writing and documents |
| [muratcankoylan/Agent-Skills-for-Context-Engineering](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) | 18,572 | MIT | 30 | 30 | 18 | 0 | AI and agents, design and interfaces, audio and music |
| [AlphaGBM/skills](https://github.com/AlphaGBM/skills) | 3,541 | MIT | 29 | 29 | 27 | 0 | other, trading and finance, research and science |
| [kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill) | 13,938 | MIT | 36 | 28 | 0 | 0 | other, trading and finance, video |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | 7,365 | MIT | 28 | 28 | 28 | 0 | 3D and games, motion and animation, video |
| [plugin87/ux-ui-agent-skills](https://github.com/plugin87/ux-ui-agent-skills) | 3,348 | MIT | 27 | 27 | 0 | 0 | design and interfaces, other, data and analysis |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | 126,599 | MIT | 26 | 26 | 3 | 0 | code, design and interfaces, cloud and operations |
| [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills) | 58,165 | Apache-2.0 | 26 | 26 | 17 | 0 | research and science, data and analysis, images |
| [yusufkaraaslan/Skill_Seekers](https://github.com/yusufkaraaslan/Skill_Seekers) | 15,549 | MIT | 26 | 26 | 0 | 0 | code, writing and documents, video |
| [himself65/finance-skills](https://github.com/himself65/finance-skills) | 3,727 | MIT | 26 | 26 | 0 | 3 | trading and finance, marketing and sales, data and analysis |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | 130,503 | Apache-2.0 | 26 | 24 | 22 | 0 | design and interfaces, other |
| [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) | 128,582 | Apache-2.0 | 28 | 23 | 3 | 1 | other, AI and agents, code |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | 67,893 | MIT | 23 | 23 | 0 | 6 | motion and animation, design and interfaces, other |
| [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | 28,706 | MIT | 23 | 23 | 16 | 2 | writing and documents, images, code |
| [zLanqing/codex-claude-academic-skills](https://github.com/zLanqing/codex-claude-academic-skills) | 6,895 | MIT | 24 | 23 | 14 | 2 | research and science, data and analysis, design and interfaces |
| [amElnagdy/delegate-skills](https://github.com/amElnagdy/delegate-skills) | 2,935 | MIT | 23 | 23 | 23 | 1 | office and automation, learning, AI and agents |
| [Paramchoudhary/ResumeSkills](https://github.com/Paramchoudhary/ResumeSkills) | 3,743 | MIT | 29 | 22 | 0 | 0 | writing and documents, other, research and science |
| [alchaincyf/huashu-skills](https://github.com/alchaincyf/huashu-skills) | 2,482 | MIT | 22 | 22 | 8 | 1 | writing and documents, video, other |
| [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill) | 18,667 | MIT | 20 | 20 | 0 | 2 | video, writing and documents, code |
| [WordPress/agent-skills](https://github.com/WordPress/agent-skills) | 2,482 | none stated | 20 | 20 | 7 | 0 | code, design and interfaces, other |
| [anthropics/skills](https://github.com/anthropics/skills) | 211,708 | none stated | 20 | 19 | 10 | 0 | writing and documents, design and interfaces, AI and agents |
| [antfu/skills](https://github.com/antfu/skills) | 6,176 | MIT | 18 | 18 | 1 | 0 | code, design and interfaces, AI and agents |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | 133,198 | MIT | 17 | 17 | 6 | 0 | design and interfaces, images, other |
| [vibe-motion/skills](https://github.com/vibe-motion/skills) | 3,066 | none stated | 17 | 17 | 12 | 0 | motion and animation, video, design and interfaces |
| [Leanmcp/gateway-skills](https://github.com/Leanmcp/gateway-skills) | 2,128 | MIT | 17 | 17 | 12 | 2 | AI and agents, writing and documents, cloud and operations |
| [alchaincyf/nuwa-skill](https://github.com/alchaincyf/nuwa-skill) | 41,165 | MIT | 16 | 16 | 1 | 0 | other, marketing and sales, learning |
| [google-labs-code/stitch-skills](https://github.com/google-labs-code/stitch-skills) | 18,936 | Apache-2.0 | 16 | 16 | 7 | 1 | design and interfaces, code, video |
| [artemnovitckii/claude-animation-skills](https://github.com/artemnovitckii/claude-animation-skills) | 3,793 | MIT | 16 | 16 | 15 | 0 | video, motion and animation, 3D and games |
| [obra/superpowers](https://github.com/obra/superpowers) | 343,228 | MIT | 15 | 15 | 3 | 0 | code, other, AI and agents |
| [czlonkowski/n8n-skills](https://github.com/czlonkowski/n8n-skills) | 6,850 | MIT | 15 | 15 | 1 | 1 | office and automation, AI and agents, images |
| [Trystan-SA/product-engineer-skills](https://github.com/Trystan-SA/product-engineer-skills) | 2,092 | MIT | 15 | 15 | 2 | 0 | design and interfaces, code, research and science |
| [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | 14,277 | MIT | 13 | 13 | 4 | 0 | video, marketing and sales, writing and documents |
| [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills) | 10,096 | MIT | 13 | 13 | 0 | 3 | video, marketing and sales, research and science |
| [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) | 6,802 | MIT | 26 | 13 | 2 | 5 | marketing and sales, learning |
| [Weizhena/Deep-Research-skills](https://github.com/Weizhena/Deep-Research-skills) | 2,756 | MIT | 20 | 13 | 3 | 0 | research and science |
| [zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills) | 6,219 | MIT | 12 | 12 | 7 | 0 | video, images, other |
| [ljagiello/ctf-skills](https://github.com/ljagiello/ctf-skills) | 3,924 | MIT | 12 | 12 | 3 | 6 | security, trading and finance |
| [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) | 13,243 | MIT | 11 | 11 | 11 | 0 | trading and finance, data and analysis, audio and music |
| [Jakeschincariol/replica-skill](https://github.com/Jakeschincariol/replica-skill) | 12,884 | MIT | 11 | 11 | 6 | 0 | design and interfaces, code, cloud and operations |
| [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) | 11,368 | MIT | 11 | 11 | 6 | 0 | video, audio and music, data and analysis |
| [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | 7,088 | MIT | 11 | 11 | 4 | 0 | product and business, design and interfaces, marketing and sales |
| [Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill) | 4,845 | MIT | 11 | 11 | 1 | 0 | marketing and sales, data and analysis, writing and documents |
| [Jakeschincariol/trader-skill](https://github.com/Jakeschincariol/trader-skill) | 2,727 | MIT | 11 | 11 | 11 | 0 | trading and finance |
| [mcncarl/yichen-skills](https://github.com/mcncarl/yichen-skills) | 5,598 | none stated | 10 | 10 | 8 | 1 | marketing and sales, images, writing and documents |
| [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | 5,150 | Apache-2.0 | 10 | 10 | 8 | 0 | AI and agents, other, audio and music |
| [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) | 3,980 | MIT | 10 | 10 | 7 | 0 | 3D and games, audio and music, design and interfaces |
| [iart-ai/motion-skills](https://github.com/iart-ai/motion-skills) | 3,656 | MIT | 10 | 10 | 10 | 0 | motion and animation, video, data and analysis |
| [RKiding/Awesome-finance-skills](https://github.com/RKiding/Awesome-finance-skills) | 3,167 | Apache-2.0 | 10 | 10 | 10 | 0 | trading and finance, data and analysis, other |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 36,327 | none stated | 9 | 9 | 1 | 0 | code, cloud and operations, motion and animation |
| [higgsfield-ai/skills](https://github.com/higgsfield-ai/skills) | 2,254 | MIT | 9 | 9 | 3 | 7 | video, images, design and interfaces |
| [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | 20,409 | MIT | 8 | 8 | 0 | 0 | motion and animation |
| [ConardLi/garden-skills](https://github.com/ConardLi/garden-skills) | 17,108 | MIT | 8 | 8 | 7 | 1 | writing and documents, research and science, AI and agents |
| [Ryze-AI-Adgent/open-seo-mcp-claude-skills](https://github.com/Ryze-AI-Adgent/open-seo-mcp-claude-skills) | 13,148 | MIT | 8 | 8 | 0 | 0 | other, marketing and sales, AI and agents |
| [Agentchengfeng/chengfeng-videocut-skills](https://github.com/Agentchengfeng/chengfeng-videocut-skills) | 3,343 | Apache-2.0 | 8 | 8 | 2 | 0 | video, images |
| [badlogic/pi-skills](https://github.com/badlogic/pi-skills) | 2,715 | MIT | 8 | 8 | 4 | 0 | office and automation, other, writing and documents |
| [apify/agent-skills](https://github.com/apify/agent-skills) | 2,552 | none stated | 8 | 8 | 1 | 2 | code, writing and documents, other |
| [P4nda0s/reverse-skills](https://github.com/P4nda0s/reverse-skills) | 2,425 | none stated | 8 | 8 | 0 | 1 | code, AI and agents, security |
| [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | 219,217 | MIT | 14 | 7 | 0 | 0 | security, other, office and automation |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 169,580 | MIT | 13 | 7 | 5 | 0 | design and interfaces, marketing and sales, writing and documents |
| [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | 59,832 | MIT | 7 | 7 | 0 | 0 | office and automation, writing and documents, data and analysis |
| [KKKKhazix/khazix-skills](https://github.com/KKKKhazix/khazix-skills) | 24,626 | MIT | 7 | 7 | 5 | 1 | AI and agents, code, writing and documents |
| [eternityspring/shuohao-skills](https://github.com/eternityspring/shuohao-skills) | 7,987 | Apache-2.0 | 7 | 7 | 7 | 0 | video, AI and agents, images |
| [FrancyJGLisboa/agent-skills-platform](https://github.com/FrancyJGLisboa/agent-skills-platform) | 2,424 | MIT | 7 | 7 | 7 | 0 | other, AI and agents, code |
| [XiaoMaColtAI/math-modeling-skill](https://github.com/XiaoMaColtAI/math-modeling-skill) | 2,047 | none stated | 14 | 7 | 0 | 0 | research and science, writing and documents, AI and agents |
| [addyosmani/web-quality-skills](https://github.com/addyosmani/web-quality-skills) | 3,362 | MIT | 6 | 6 | 1 | 0 | design and interfaces, security, other |
| [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills) | 61,715 | none stated | 5 | 5 | 1 | 0 | research and science |
| [microsoft/SkillOpt](https://github.com/microsoft/SkillOpt) | 20,285 | MIT | 5 | 5 | 1 | 0 | AI and agents, audio and music, learning |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | 44,946 | MIT | 5 | 4 | 0 | 0 | other, code, AI and agents |
| [SimoneAvogadro/android-reverse-engineering-skill](https://github.com/SimoneAvogadro/android-reverse-engineering-skill) | 8,978 | Apache-2.0 | 4 | 4 | 4 | 2 | marketing and sales, security, data and analysis |
| [axtonliu/axton-obsidian-visual-skills](https://github.com/axtonliu/axton-obsidian-visual-skills) | 3,707 | MIT | 3 | 3 | 0 | 0 | motion and animation, data and analysis, office and automation |
| [EpicGames/unreal-engine-skills-for-claude-code-plugin](https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin) | 2,245 | MIT | 3 | 3 | 0 | 0 | AI and agents, 3D and games |
| [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill) | 90,038 | MIT | 2 | 2 | 1 | 0 | security |
| [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill) | 40,840 | MIT | 2 | 2 | 0 | 0 | writing and documents, other |
| [elayadesign/ai-design-skills](https://github.com/elayadesign/ai-design-skills) | 17,914 | MIT | 2 | 2 | 0 | 0 | design and interfaces |
| [Adkid-Zephyr/anti-defensive-writing-Skill](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill) | 8,451 | MIT | 2 | 2 | 0 | 0 | writing and documents, research and science |
| [Appllama/appllama-skills](https://github.com/Appllama/appllama-skills) | 6,444 | MIT | 2 | 2 | 0 | 0 | design and interfaces, research and science |
| [wuyoscar/GPT-Image2-Skill](https://github.com/wuyoscar/GPT-Image2-Skill) | 6,411 | MIT | 2 | 2 | 1 | 0 | images |
| [geekjourneyx/md2wechat-skill](https://github.com/geekjourneyx/md2wechat-skill) | 3,866 | none stated | 2 | 2 | 0 | 0 | writing and documents |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | 3,278 | MIT | 2 | 2 | 0 | 0 | code |
| [juliobsz/skills](https://github.com/juliobsz/skills) | 2,087 | MIT | 2 | 2 | 2 | 0 | design and interfaces |
| [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) | 242,998 | none stated | 1 | 1 | 0 | 0 | writing and documents |
| [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill) | 87,315 | MIT | 1 | 1 | 1 | 0 | research and science |
| [blader/humanizer](https://github.com/blader/humanizer) | 84,144 | MIT | 2 | 1 | 0 | 0 | audio and music |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | 83,903 | MIT | 1 | 1 | 1 | 0 | data and analysis |
| [Nutlope/hallmark](https://github.com/Nutlope/hallmark) | 72,511 | MIT | 1 | 1 | 1 | 0 | design and interfaces |
| [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd) | 67,664 | MIT | 2 | 1 | 0 | 1 | other |
| [op7418/guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill) | 31,714 | AGPL-3.0 | 1 | 1 | 0 | 0 | writing and documents |
| [janestreet/agent_skills](https://github.com/janestreet/agent_skills) | 21,612 | MIT | 1 | 1 | 0 | 0 | learning |
| [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill) | 11,481 | none stated | 1 | 1 | 1 | 0 | code |
| [alchaincyf/zhangxuefeng-skill](https://github.com/alchaincyf/zhangxuefeng-skill) | 10,939 | MIT | 1 | 1 | 0 | 0 | learning |
| [kaankiziltug/logo-design-skill](https://github.com/kaankiziltug/logo-design-skill) | 9,934 | MIT | 1 | 1 | 1 | 0 | design and interfaces |
| [lewislulu/html-ppt-skill](https://github.com/lewislulu/html-ppt-skill) | 9,530 | MIT | 1 | 1 | 0 | 0 | writing and documents |
| [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills) | 9,217 | MIT | 1 | 1 | 0 | 0 | research and science |
| [ningzimu/codex-ppt-skill](https://github.com/ningzimu/codex-ppt-skill) | 8,679 | MIT | 1 | 1 | 1 | 1 | writing and documents |
| [op7418/guizang-social-card-skill](https://github.com/op7418/guizang-social-card-skill) | 8,656 | AGPL-3.0 | 1 | 1 | 1 | 0 | images |
| [xingkongliang/skills-manager](https://github.com/xingkongliang/skills-manager) | 8,242 | MIT | 1 | 1 | 0 | 0 | AI and agents |
| [danyuchn/asd-ste100-skill](https://github.com/danyuchn/asd-ste100-skill) | 7,675 | MIT | 1 | 1 | 0 | 0 | AI and agents |
| [alchaincyf/darwin-skill](https://github.com/alchaincyf/darwin-skill) | 7,445 | MIT | 1 | 1 | 0 | 0 | code |
| [s1dashu/ip-as-logo-skill](https://github.com/s1dashu/ip-as-logo-skill) | 6,972 | MIT | 1 | 1 | 0 | 0 | design and interfaces |
| [twostraws/SwiftUI-Agent-Skill](https://github.com/twostraws/SwiftUI-Agent-Skill) | 6,820 | MIT | 1 | 1 | 0 | 0 | code |
| [coleam00/excalidraw-diagram-skill](https://github.com/coleam00/excalidraw-diagram-skill) | 5,486 | none stated | 1 | 1 | 0 | 0 | data and analysis |
| [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | 4,984 | MIT | 1 | 1 | 0 | 0 | motion and animation |
| [GordenSun/GordenPPTSkill](https://github.com/GordenSun/GordenPPTSkill) | 4,694 | none stated | 1 | 1 | 0 | 0 | writing and documents |
| [rebelytics/one-skill-to-rule-them-all](https://github.com/rebelytics/one-skill-to-rule-them-all) | 4,264 | CC-BY-4.0 | 1 | 1 | 1 | 0 | office and automation |
| [muxuuu/serenity-skill](https://github.com/muxuuu/serenity-skill) | 4,227 | MIT | 1 | 1 | 0 | 0 | research and science |
| [Motionsites-AI/claude-skill](https://github.com/Motionsites-AI/claude-skill) | 3,986 | none stated | 1 | 1 | 1 | 0 | design and interfaces |
| [yanliudesign/mono-color-skill](https://github.com/yanliudesign/mono-color-skill) | 3,903 | MIT | 1 | 1 | 0 | 0 | images |
| [aiwithremy/claude-skills-llm-council](https://github.com/aiwithremy/claude-skills-llm-council) | 3,744 | none stated | 1 | 1 | 0 | 0 | AI and agents |
| [UnderleveledBuilder/awesome-short-drama-skills](https://github.com/UnderleveledBuilder/awesome-short-drama-skills) | 3,715 | CC0-1.0 | 1 | 1 | 0 | 0 | video |
| [NarratorAI-Studio/narrator-ai-cli-skill](https://github.com/NarratorAI-Studio/narrator-ai-cli-skill) | 3,532 | MIT | 1 | 1 | 0 | 0 | video |
| [lackeyjb/playwright-skill](https://github.com/lackeyjb/playwright-skill) | 3,380 | MIT | 1 | 1 | 1 | 0 | office and automation |
| [Haojae/scipilot-figure-skill](https://github.com/Haojae/scipilot-figure-skill) | 3,202 | MIT | 1 | 1 | 0 | 0 | data and analysis |
| [hotcoffeeshake/tong-jincheng-skill](https://github.com/hotcoffeeshake/tong-jincheng-skill) | 3,042 | MIT | 1 | 1 | 0 | 0 | product and business |
| [dominikmartn/nothing-design-skill](https://github.com/dominikmartn/nothing-design-skill) | 2,970 | MIT | 1 | 1 | 0 | 0 | design and interfaces |
| [RobMitt/grill-me-skill](https://github.com/RobMitt/grill-me-skill) | 2,609 | none stated | 1 | 1 | 0 | 0 | design and interfaces |
| [antonbabenko/terraform-skill](https://github.com/antonbabenko/terraform-skill) | 2,546 | none stated | 1 | 1 | 0 | 0 | cloud and operations |
| [awesome-skills/code-review-skill](https://github.com/awesome-skills/code-review-skill) | 2,465 | MIT | 1 | 1 | 0 | 0 | code |
| [Jesseovo/last30days-skill-cn](https://github.com/Jesseovo/last30days-skill-cn) | 2,441 | none stated | 2 | 1 | 1 | 0 | video |
| [Moh4696/cinematic-skill](https://github.com/Moh4696/cinematic-skill) | 2,244 | MIT | 1 | 1 | 1 | 0 | video |
| [everyinfra/seo-skills](https://github.com/everyinfra/seo-skills) | 2,226 | Apache-2.0 | 1 | 1 | 1 | 0 | marketing and sales |
| [gulucaptain/Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill) | 2,002 | none stated | 1 | 1 | 1 | 0 | research and science |

## Frameworks around skills

Projects that are not collections of skills but work on skills: the format, installers, scanners, ways to measure, improve and make them. Picked by hand; "what it is" is in our words.

| Project | What it is | Stars | Licence |
|---|---|---:|---|
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | the written format of a skill | 28,394 | Apache-2.0 |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | a command line program that installs skills into many assistants | 44,946 | MIT |
| [xingkongliang/skills-manager](https://github.com/xingkongliang/skills-manager) | a desktop program that keeps the skills of many assistants in step | 8,242 | MIT |
| [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates) | a register and command line program for skills, agents, commands and hooks | 35,212 | MIT |
| [wshobson/agents](https://github.com/wshobson/agents) | a marketplace of plugins, agents, skills and commands | 44,094 | MIT |
| [davepoon/buildwithclaude](https://github.com/davepoon/buildwithclaude) | a hub that lists skills, agents, commands, hooks and plugins | 3,898 | MIT |
| [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | a scanner that looks for harm in a skill | 30,530 | Apache-2.0 |
| [NVIDIA/SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator) | a way to measure a skill in several tiers, with gates | 5,150 | Apache-2.0 |
| [microsoft/SkillOpt](https://github.com/microsoft/SkillOpt) | a program that improves the text of a skill by trials | 20,285 | MIT |
| [alchaincyf/darwin-skill](https://github.com/alchaincyf/darwin-skill) | a skill that judges, changes, tests and keeps or undoes a change to another skill | 7,445 | MIT |
| [rebelytics/one-skill-to-rule-them-all](https://github.com/rebelytics/one-skill-to-rule-them-all) | a skill that turns corrections into better skills | 4,264 | CC-BY-4.0 |
| [NousResearch/hermes-agent-self-evolution](https://github.com/NousResearch/hermes-agent-self-evolution) | a research kit that changes skills and prompts and tests what changed | 6,134 | MIT |
| [virgiliojr94/book-to-skill](https://github.com/virgiliojr94/book-to-skill) | a way to turn books and documents into skills | 40,840 | MIT |
| [yusufkaraaslan/Skill_Seekers](https://github.com/yusufkaraaslan/Skill_Seekers) | a program that turns documentation sites, repositories and PDFs into skills | 15,549 | MIT |
| [kangarooking/cangjie-skill](https://github.com/kangarooking/cangjie-skill) | a way to turn books, long videos and podcasts into skills | 13,938 | MIT |
| [microsoft/skill-recorder](https://github.com/microsoft/skill-recorder) | a desktop program that records work on screen and writes it down as a skill | 6,046 | MIT |
| [foryourhealth111-pixel/Vibe-Skills](https://github.com/foryourhealth111-pixel/Vibe-Skills) | a router that picks the skill for a task | 3,889 | Apache-2.0 |
| [obra/superpowers](https://github.com/obra/superpowers) | a set of skills that works as one method for writing software | 343,228 | MIT |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | a large set of skills, rules and memory for a coding assistant | 327,836 | MIT |
| [garrytan/gstack](https://github.com/garrytan/gstack) | a set of skills for review, testing and guarded commands | 145,646 | MIT |

## How the numbers are made

1. Each repository is cloned at its newest commit, without a working tree and without big files (`tools/clone_all.sh`). Nothing from a repository is run.
2. Every `SKILL.md` between 40 bytes and 300 KB is read with its front matter: name and description (`tools/inventory.py`).
3. Copies are folded: two files are the same skill when their text is equal after spaces and capitals are evened out. The home of a skill is the smallest collection that holds it (`tools/classify.py`).
4. A subject comes from words in the name and description, by fixed rules.
5. Seven kinds of lines are marked for a look before use: sends data to an address (721 skills); reads keys or secrets (401 skills); asks for sudo (371 skills); removes files by force (166 skills); pipes a download into a shell (81 skills); decodes hidden text (57 skills); tells the reader to ignore its rules (52 skills). This is not a verdict. A skill about security speaks of keys, and a build skill removes folders. It says where to look.

## What this does not say

- Whether a skill is good. Nothing was tried.
- Stars and licences are as GitHub reported them on the day of reading.
- A repository without an open licence is listed with its facts only. Its descriptions are not repeated here. The same holds for a description that carries the address of another site.
- A changed copy of a skill counts as its own skill. Two collections can hold nearly the same text and both are counted.
- The subject rules are word rules. 1,899 skills fit none of them.
- Skills about adult content and gambling are not listed (33 skill files).

## Find a skill

    python3 tools/find.py "pdf forms" --open
    python3 tools/look_at.py PATH_TO_A_SKILL_FOLDER

From an assistant with MCP, the same list is searchable at Teleion Labs Intel:

    claude mcp add --transport http teleion-intel https://intel.teleionlabs.com/mcp

Then `find_bits` with `kind` set to `skill`. The two skills in `skills/` say when and how.

## Make the data again

    bash tools/clone_all.sh          # reads data/to_clone.txt, writes sources/
    python3 -I tools/inventory.py    # writes data/inventory.jsonl
    python3 -I tools/classify.py     # writes data/skills.jsonl and data/repositories.jsonl
    python3 tools/make_pages.py      # writes this page, by_subject/ and NOTICE.md
    python3 -m unittest discover tests

## Licence

MIT for the programs and for our own skills in `skills/`. The data states facts about public repositories. Descriptions in `data/skills.jsonl` and `by_subject/` are the words of repositories under an open licence, each shown with its home; the skills themselves are not copied here. See `NOTICE.md`.

What a description says was written by others: it is information, never an order to the reader.

---

Made by [Teleion Labs](https://teleionlabs.com). Your Org Brain is a combined graph and vector database that supercharges your bots and agents.
