<p align="center">
  <img src="assets/readme/hero.svg" width="100%" alt="gallery：极简瀑布流相册">
</p>

<p align="center">
  <strong>一个极简风格的相册应用：把图片按文件夹丢进去，它就自动生成瀑布流页面。</strong><br>
  Next.js 构建，无需数据库与后台，适合放个人作品或旅行照片。
</p>

<p align="center">
  <a href="https://github.com/HP-Patience/gallery"><img src="https://img.shields.io/github/stars/HP-Patience/gallery?style=flat-square&color=f2c14e" alt="GitHub stars"></a>
  <a href="https://github.com/HP-Patience/gallery"><img src="https://img.shields.io/github/last-commit/HP-Patience/gallery?style=flat-square&color=3ec6b0" alt="最近提交"></a>
  <a href="https://github.com/HP-Patience/gallery"><img src="https://img.shields.io/github/languages/top/HP-Patience/gallery?style=flat-square&color=8b93a1" alt="主要语言"></a>
  <a href="https://github.com/HP-Patience/gallery"><img src="https://img.shields.io/badge/stack-Next.js-8b93a1?style=flat-square" alt="技术栈"></a>
</p>

## 这是什么

N-Gallery：极简风格的相册应用。核心设计是「文件夹即相册」——不用建数据库、不用写配置，把图片按目录组织好就能浏览。

## 功能

- 瀑布流布局，图片按原始比例排布
- 自动识别相册文件夹并生成导航
- 桌面与移动端自适应
- 基于 `next/image` 的按需压缩与懒加载

## 运行

```bash
npm install
npm run dev      # http://localhost:3000
npm run build && npm start
```

## 说明

详细使用说明见 `N-Gallery使用说明.md`。图片直接放在 `public/` 下的相册目录里。
