# Endpoint Params

## add_text

- Method: `POST`
- Path: `/cut_jianying/add_text`
- 用途: `添加文字`

### 请求参数

- `text` (string, required): 文本内容（必填，核心显示内容）
- `start` (number, required): 文本在时间线的起始时间（秒，必填）
- `end` (number, required): 文本在时间线的结束时间（秒，必填）
- `draft_id` (string, optional): 草稿ID（选填，用于关联操作的草稿）
- `transform_y` (number, optional): 垂直偏移，相对值（以视频中心为原点，对应视频高度）, - 垂直移动像素 = transform_y \* 视频高度
- `transform_y_px` (integer, optional): 垂直移动参数，像素值
- `transform_x` (number, optional): 水平偏移，相对值（以视频中心为原点，对应视频宽度）。 - 水平移动像素 = transform_x \* 视频宽度
- `transform_x_px` (integer, optional): 水平移动参数，像素值
- `scale_x` (number, optional): 水平方向缩放，相对值，默认为1
- `scale_y` (number, optional): 垂直方向缩放，相对值，默认为1
- `font` (string, optional): 字体（选填，默认系统），用get_font_types查看支持的字体
- `align` (enum<integer>, optional): 对齐方式，0左对齐，1居中，2右对齐，默认为1
- `rotation` (number, optional): 旋转角度（选填，默认0.0）
- `font_color` (string, optional): 字体颜色（选填，默认红色#FF0000）
- `font_size` (integer, optional): 字体大小（选填，默认8.0）
- `bold` (boolean, optional): 是否加粗
- `italic` (boolean, optional): 是否斜体
- `underline` (boolean, optional): 是否下划线
- `track_name` (string, optional): 轨道名，默认text_main
- `relative_index` (integer, optional): 轨道相对位置，越大越靠上
- `vertical` (boolean, optional): 是否垂直显示（选填，默认false）
- `font_alpha` (number, optional): 字体透明度（选填，默认1.0，范围0.0-1.0）
- `fixed_width` (number, optional): 宽度限制，-1表示不限制，1表示一个画布宽度，默认不限制
- `fixed_height` (number, optional): 高度限制，-1表示不限制，1表示一个画布高度，默认不限制
- `border_alpha` (number, optional): 描边透明度（选填，默认1.0）
- `border_color` (string, optional): 描边颜色（选填，默认黑色#000000）
- `border_width` (integer, optional): 描边宽度（选填，默认0.0）
- `background_color` (string, optional): 背景颜色（选填，默认黑色#000000）
- `background_style` (integer, optional): 背景样式（选填，0或者2，默认0）
- `background_alpha` (number, optional): 背景透明度（选填，默认0.0）
- `background_round_radius` (number, optional): 背景圆角（选填，默认0，取值范围0-1）
- `background_height` (number, optional): 背景高度占比（选填，默认0.14，范围0.0-1.0）
- `background_width` (number, optional): 背景宽度占比（选填，默认0.14，范围0.0-1.0）
- `background_horizontal_offset` (number, optional): 背景水平偏移（选填，默认0.5，范围0.0-1.0，0.5为水平居中）
- `background_vertical_offset` (number, optional): 背景垂直偏移（选填，默认0.5，范围0.0-1.0，0.5为垂直居中）
- `shadow_enabled` (boolean, optional): 是否启用阴影（选填，默认false，true为启用阴影效果）
- `shadow_alpha` (number, optional): 阴影透明度（选填，默认0.9，范围0.0-1.0）
- `shadow_angle` (number, optional): 阴影角度（选填，默认-45.0，范围-180.0-180.0，单位为度）
- `shadow_color` (string, optional): 阴影颜色（选填，默认#000000，支持十六进制颜色码）
- `shadow_distance` (integer, optional): 阴影距离（选填，默认5.0，范围0-100，控制阴影与文本的间距）
- `shadow_smoothing` (number, optional): 阴影平滑度（选填，默认0.15，范围0.0-1.0，值越大阴影越模糊）
- `intro_animation` (string, optional): 入场动画，用get_text_intro_types工具查看支持的入场动画
- `intro_duration` (number, optional): 入场动画持续时间（秒，选填，默认0.5）
- `outro_animation` (string, optional): 出场动画，用get_text_outro_types查看支持的出场动画
- `outro_duration` (number, optional): 出场动画持续时间（秒，选填，默认0.5）
- `loop_animation` (string, optional): 循环动画，用get_text_loop_anim_types查看支持的循环动画
- `loop_duration` (number, optional): 循环动画持续时间，单位秒
- `width` (integer, optional): 画布宽度（选填，默认1080）
- `height` (integer, optional): 画布高度（选填，默认1920）
- `text_styles` (array, optional): 结束字符位置，不包含
- `bubble_effect_id` (string, optional): 气泡效果ID（选填）
- `bubble_resource_id` (string, optional): 气泡资源ID（选填）
- `effect_effect_id` (string, optional): 花字效果ID，使用search_artist搜索花字id
- `letter_spacing` (integer, optional): 字符间距（选填）
- `line_spacing` (integer, optional): 行间距（选填）

### 示例请求

```bash
curl --location --request POST 'https://open.vectcut.com/cut_jianying/add_text' \
--header 'Authorization: Bearer  <token>' \
--header 'Content-Type: application/json' \
--data-raw '{
    "text": "你好!Hello",  // 文本内容（必填，核心显示内容）
    "start": 0,  // 文本在时间线的起始时间（秒，必填）
    "end": 5,  // 文本在时间线的结束时间（秒，必填）
    "draft_id": "your_draft_id",  // 草稿ID（选填，用于关联操作的草稿）
    "transform_y": 0,  // Y轴变换参数（选填，默认0）
    "transform_x": 0,  // X轴变换参数（选填，默认0）
    "font": "文轩体",  // 字体（选填，默认"系统"）
    "font_color": "#FF0000",  // 字体颜色（选填，默认红色#FF0000）
    "font_size": 8.0,  // 字体大小（选填，默认8.0）
    "track_name": "text_main",  // 轨道名称（选填，默认"text_main"）
    "vertical": false,  // 是否垂直显示（选填，默认false）
    "font_alpha": 1.0,  // 字体透明度（选填，默认1.0，范围0.0-1.0）
    "fixed_width": -1,  // 固定宽度（选填，默认-1，-1表示不固定）
    "fixed_height": -1,  // 固定高度（选填，默认-1，-1表示不固定）
    // 描边参数
    "border_alpha": 1.0,  // 描边透明度（选填，默认1.0）
    "border_color": "#000000",  // 描边颜色（选填，默认黑色#000000）
    "border_width": 0.0,  // 描边宽度（选填，默认0.0）
    // 背景参数
    "background_color": "#000000",  // 背景颜色（选填，默认黑色#000000）
    "background_style": 0,  // 背景样式（选填，默认0，需与业务支持的样式枚举匹配）
    "background_alpha": 0.0,  // 背景透明度（选填，默认0.0）
    // 入场动画
    "intro_animation": "向下飞入",  // 入场动画类型（选填，如"向下飞入"等）
    "intro_duration": 0.5,  // 入场动画持续时间（秒，选填，默认0.5）
    // 出场动画
    "outro_animation": "向下滑动",  // 出场动画类型（选填，如"向下滑动"淡出等）
    "outro_duration": 0.5,  // 出场动画持续时间（秒，选填，默认0.5）
    "width": 1080,  // 画布宽度（选填，默认1080）
    "height": 1920,  // 画布高度（选填，默认1920）
    "text_styles": [
        {
            "start": 0, // 开始字符位置，包含
            "end": 2,  // 结束字符位置，不包含
            "style": {
                "size": 50.0,
                "bold": true,
                "italic": true,
                "underline": true,
                "color": "#00FF00"
            },
            "border": {
                "alpha": 1,
                "color": "#FFFFFF",
                "width": 40
            },
            "font": "挥墨体"
        }
    ]
}'
```

### 关键响应字段

- `success`
- `error`
- `output`
- `purchase_link`
- `output.draft_id`
- `output.draft_url`

## add_subtitle

- Method: `POST`
- Path: `/cut_jianying/add_subtitle`
- 用途: `添加srt格式字幕，快速，但是支持的属性比add_text方法少`

### 请求参数

- `srt` (string, required): 字幕内容或SRT文件URL（必填，支持直接传字幕文本或文件路径/URL）
- `draft_id` (string, optional): 草稿ID（选填，用于指定要添加字幕的草稿）
- `time_offset` (number, optional): 字幕时间偏移量（秒），可整体调整字幕显示时间，例如1.5表示所有字幕向后偏移1.5秒开始
- `font_size` (integer, optional): 字体大小（选填，默认5.0）
- `font` (string, optional): 字体，通过get_font_types查看支持的字体
- `bold` (boolean, optional): 是否加粗（选填，默认false）
- `italic` (boolean, optional): 是否斜体（选填，默认false）
- `underline` (boolean, optional): 是否下划线（选填，默认false）
- `font_color` (string, optional): 字体颜色（选填，默认白色#FFFFFF，支持十六进制色值）
- `vertical` (boolean, optional): 是否垂直字幕显示（选填，默认false）
- `alpha` (number, optional): 字体透明度（选填，默认1，范围0-1，1为完全不透明）
- `border_alpha` (number, optional): 边框透明度（选填，默认1.0）
- `border_color` (string, optional): 边框颜色（选填，默认黑色#000000）
- `border_width` (integer, optional): 边框宽度（选填，默认0.0）
- `background_color` (string, optional): 背景颜色（选填，默认黑色#000000）
- `background_style` (integer, optional): 背景样式（选填，0或者2，默认0）
- `background_alpha` (number, optional): 背景透明度（选填，默认0.0）
- `transform_x` (number, optional): 水平偏移，相对值（选填，默认0.0）
- `transform_x_px` (integer, optional)
- `transform_y` (number, optional): 垂直偏移，相对值（选填，默认-0.8）
- `transform_y_px` (integer, optional)
- `scale_x` (number, optional): 水平缩放比例（选填，默认1.0）
- `scale_y` (number, optional): 垂直缩放比例（选填，默认1.0）
- `rotation` (number, optional): 旋转角度（选填，默认0.0，单位为度）
- `track_name` (string, optional)
- `width` (integer, optional): 画布宽度（选填，默认1080）
- `height` (integer, optional): 画布高度（选填，默认1920）

### 示例请求

```bash
curl --location --request POST 'https://open.vectcut.com/cut_jianying/add_subtitle' \
--header 'Authorization: Bearer  <token>' \
--header 'Content-Type: application/json' \
--data-raw '{
    "srt": "1\\n00:00:00,000 --> 00:00:04,433\\n你333好，我是孙观楠开发的剪映草稿助手。",  // 字幕内容或SRT文件URL（必填，支持直接传字幕文本或文件路径/URL）
    "draft_id": "your_draft_id_123",  // 草稿ID（选填，用于指定要添加字幕的草稿）
    "time_offset": 0.0,  // 字幕时间偏移量（秒，选填，默认0.0，可整体调整字幕显示时间）
    // 字体样式参数
    "font_size": 5.0,  // 字体大小（选填，默认5.0）
    "font": "挥墨体",
    "bold": false,  // 是否加粗（选填，默认false）
    "italic": false,  // 是否斜体（选填，默认false）
    "underline": false,  // 是否下划线（选填，默认false）
    "font_color": "#FFFFFF",  // 字体颜色（选填，默认白色#FFFFFF，支持十六进制色值）
    "vertical": false,  // 是否垂直显示（选填，默认false）
    "alpha": 1,  // 字体透明度（选填，默认1，范围0-1，1为完全不透明）
    // 边框参数
    "border_alpha": 1.0,  // 边框透明度（选填，默认1.0）
    "border_color": "#000000",  // 边框颜色（选填，默认黑色#0a00000）
    "border_width": 0.0,  // 边框宽度（选填，默认0.0）
    // 背景参数
    "background_color": "#000000",  // 背景颜色（选填，默认黑色#000000）
    "background_style": 0,  // 背景样式（选填，默认0，需与业务支持的样式枚举匹配，如0为无背景、1为矩形背景等）
    "background_alpha": 0.0,  // 背景透明度（选填，默认0.0）
    // 图像调节参数
    "transform_x": 0.0,  // X轴位置偏移（选填，默认0.0）
    "transform_y": -0.8,  // Y轴位置偏移（选填，默认-0.8）
    "scale_x": 1.0,  // X轴缩放比例（选填，默认1.0）
    "scale_y": 1.0,  // Y轴缩放比例（选填，默认1.0）
    "rotation": 0.0,  // 旋转角度（选填，默认0.0，单位为度）
    "track_name": "subtitle",  // 轨道名称（选填，默认"subtitle"）
    "width": 1080,  // 画布宽度（选填，默认1080）
    "height": 1920  // 画布高度（选填，默认1920）
}'
```

### 关键响应字段

- `success`
- `error`
- `output`
- `purchase_link`
- `output.draft_id`
- `output.draft_url`

## add_text_template

- Method: `POST`
- Path: `/cut_jianying/add_text_template`
- 用途: ``

### 请求参数

- `template_id` (string, required)
- `texts` (array, optional)
- `start` (number, optional): 目标轨道的开始时间，默认0
- `end` (number, optional): 目标轨道的结束时间，默认模版持续时间
- `draft_id` (string, optional): 草稿id，为空表示创建新草稿
- `transform_y` (number, optional)
- `transform_y_px` (integer, optional)
- `transform_x` (number, optional)
- `transform_x_px` (integer, optional)
- `rotation` (number, optional)
- `scale_x` (number, optional)
- `scale_y` (number, optional)
- `track_name` (string, optional)
- `width` (integer, optional)
- `height` (integer, optional)

### 示例请求

```bash
curl --location --request POST 'https://open.vectcut.com/cut_jianying/add_text_template' \
--header 'Authorization: Bearer  <token>' \
--header 'Content-Type: application/json' \
--data-raw '{
    "template_id": "7393022390638251303"
}'
```

### 关键响应字段

- `success`
- `error`
- `output`
- `purchase_link`
- `output.draft_id`
- `output.draft_url`

## search_artist

- Method: `POST`
- Path: `/cut_jianying/artist/search_artist`
- 用途: `搜索花字。从返回结果中获取：data.data.effect_item_list.common_attr.effect_id，将它填入add_text的effect_effect_id即可设置花字`

### 请求参数

- `Content-Type` (string, optional)

### 示例请求

```bash
curl --location --request POST 'https://open.vectcut.com/cut_jianying/artist/search_artist?keyword=红色&offset=0' \
--header 'Authorization: Bearer  <token>' \
--header 'Content-Type: application/json'
```

### 关键响应字段

- `success`
- `data`
- `status_code`
