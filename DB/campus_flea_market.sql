-- ----------------------------
-- Chat2DB export data , export time: 2026-05-08 14:37:32
-- ----------------------------
SET FOREIGN_KEY_CHECKS=0;
-- ----------------------------
-- Table structure for table admin_user
-- ----------------------------
DROP TABLE IF EXISTS `admin_user`;
CREATE TABLE `admin_user` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '管理员ID',
  `username` varchar(50) NOT NULL COMMENT '用户名',
  `password` varchar(100) NOT NULL COMMENT '登录密码',
  `real_name` varchar(50) DEFAULT NULL COMMENT '真实姓名',
  `avatar` varchar(255) DEFAULT NULL COMMENT '头像路径',
  `last_login_time` datetime DEFAULT NULL COMMENT '最后登录时间',
  `create_time` datetime NOT NULL COMMENT '创建时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_admin_username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8 COMMENT='管理员表';

-- ----------------------------
-- Records of admin_user
-- ----------------------------
INSERT INTO `admin_user` (`id`,`username`,`password`,`real_name`,`avatar`,`last_login_time`,`create_time`)  VALUES ('1','admin','$2b$12$gDPYyIZ/JiSCEtK9lXlvOuANx1A19iZWappxxiX3rDoLZOCKIHZEG','唐启明','/upload/avatar_admin.jpg','2026-05-05 22:59:46','2026-04-26 10:00:00');
INSERT INTO `admin_user` (`id`,`username`,`password`,`real_name`,`avatar`,`last_login_time`,`create_time`)  VALUES ('2','manager','$2b$12$G7dlmTeZhXocAcWu33yFUuaTsf3bfwZgY1T5CC7ZltbpZSHm8e5N2','郭嘉诚','/upload/avatar_admin2.jpg','2026-05-03 14:20:00','2026-04-27 11:00:00');
-- ----------------------------
-- Table structure for table banner
-- ----------------------------
DROP TABLE IF EXISTS `banner`;
CREATE TABLE `banner` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '横幅ID',
  `title` varchar(100) DEFAULT NULL COMMENT '标题',
  `image` varchar(255) NOT NULL COMMENT '图片路径',
  `link` varchar(255) DEFAULT NULL COMMENT '跳转链接',
  `position` varchar(30) NOT NULL DEFAULT 'home' COMMENT '展示位置',
  `sort` int(11) NOT NULL DEFAULT '0' COMMENT '排序序号',
  `status` tinyint(4) NOT NULL DEFAULT '1' COMMENT '状态',
  `create_time` datetime NOT NULL COMMENT '创建时间',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8 COMMENT='Banner表';

-- ----------------------------
-- Records of banner
-- ----------------------------
INSERT INTO `banner` (`id`,`title`,`image`,`link`,`position`,`sort`,`status`,`create_time`)  VALUES ('1','首页主Banner · 闲置好价','/upload/banner_home1.jpg','/goods','home','1',1,'2026-04-29 06:53:00');
INSERT INTO `banner` (`id`,`title`,`image`,`link`,`position`,`sort`,`status`,`create_time`)  VALUES ('2','首页副Banner · 毕业转出','/upload/banner_home2.jpg','/goods?tag=graduation','home','2',1,'2026-04-29 06:53:00');
INSERT INTO `banner` (`id`,`title`,`image`,`link`,`position`,`sort`,`status`,`create_time`)  VALUES ('3','首页Banner · 教材专区','/upload/banner_home3.jpg','/goods?category=1','home','3',1,'2026-04-30 06:53:00');
INSERT INTO `banner` (`id`,`title`,`image`,`link`,`position`,`sort`,`status`,`create_time`)  VALUES ('4','列表页横幅','/upload/banner_list.jpg',NULL,'list','1',1,'2026-05-03 06:53:00');
INSERT INTO `banner` (`id`,`title`,`image`,`link`,`position`,`sort`,`status`,`create_time`)  VALUES ('5','详情页横幅','/upload/banner_detail.jpg',NULL,'detail','1',1,'2026-05-03 06:53:00');
INSERT INTO `banner` (`id`,`title`,`image`,`link`,`position`,`sort`,`status`,`create_time`)  VALUES ('6','用户中心横幅','/upload/banner_user.jpg',NULL,'user','1',1,'2026-05-03 06:53:00');
INSERT INTO `banner` (`id`,`title`,`image`,`link`,`position`,`sort`,`status`,`create_time`)  VALUES ('7','登录页背景','/upload/banner_login.jpg',NULL,'login','1',1,'2026-05-03 06:53:00');
INSERT INTO `banner` (`id`,`title`,`image`,`link`,`position`,`sort`,`status`,`create_time`)  VALUES ('8','首页分类横幅','/upload/banner_category.jpg','/goods','home','4',1,'2026-05-04 06:53:00');
-- ----------------------------
-- Table structure for table category
-- ----------------------------
DROP TABLE IF EXISTS `category`;
CREATE TABLE `category` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '分类ID',
  `name` varchar(50) NOT NULL COMMENT '分类名称',
  `icon` varchar(255) DEFAULT NULL COMMENT '分类图标',
  `sort` int(11) NOT NULL DEFAULT '0' COMMENT '排序序号',
  `status` tinyint(4) NOT NULL DEFAULT '1' COMMENT '状态',
  `create_time` datetime NOT NULL COMMENT '创建时间',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8 COMMENT='商品分类表';

-- ----------------------------
-- Records of category
-- ----------------------------
INSERT INTO `category` (`id`,`name`,`icon`,`sort`,`status`,`create_time`)  VALUES ('1','教材书籍','/upload/cat_book.jpg','1',1,'2026-04-27 09:00:00');
INSERT INTO `category` (`id`,`name`,`icon`,`sort`,`status`,`create_time`)  VALUES ('2','电子产品','/upload/cat_digital.jpg','2',1,'2026-04-27 09:01:00');
INSERT INTO `category` (`id`,`name`,`icon`,`sort`,`status`,`create_time`)  VALUES ('3','生活用品','/upload/cat_life.jpg','3',1,'2026-04-27 09:02:00');
INSERT INTO `category` (`id`,`name`,`icon`,`sort`,`status`,`create_time`)  VALUES ('4','服饰鞋包','/upload/cat_clothes.jpg','4',1,'2026-04-27 09:03:00');
INSERT INTO `category` (`id`,`name`,`icon`,`sort`,`status`,`create_time`)  VALUES ('5','运动器材','/upload/cat_sport.jpg','5',1,'2026-04-27 09:04:00');
INSERT INTO `category` (`id`,`name`,`icon`,`sort`,`status`,`create_time`)  VALUES ('6','乐器文玩','/upload/cat_music.jpg','6',1,'2026-04-27 09:05:00');
INSERT INTO `category` (`id`,`name`,`icon`,`sort`,`status`,`create_time`)  VALUES ('7','美妆护肤','/upload/cat_beauty.jpg','7',1,'2026-04-27 09:06:00');
INSERT INTO `category` (`id`,`name`,`icon`,`sort`,`status`,`create_time`)  VALUES ('8','其他闲置','/upload/cat_other.jpg','8',1,'2026-04-27 09:07:00');
-- ----------------------------
-- Table structure for table comment
-- ----------------------------
DROP TABLE IF EXISTS `comment`;
CREATE TABLE `comment` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '评价ID',
  `goods_id` int(11) NOT NULL COMMENT '商品编号',
  `order_id` int(11) NOT NULL COMMENT '订单编号',
  `user_id` int(11) NOT NULL COMMENT '评价人编号',
  `rating` tinyint(4) NOT NULL DEFAULT '5' COMMENT '评分',
  `content` varchar(1000) DEFAULT NULL COMMENT '评价内容',
  `reply` varchar(1000) DEFAULT NULL COMMENT '卖家回复',
  `status` tinyint(4) NOT NULL DEFAULT '1' COMMENT '状态',
  `create_time` datetime NOT NULL COMMENT '评价时间',
  PRIMARY KEY (`id`),
  KEY `idx_goods` (`goods_id`),
  KEY `idx_user` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8 COMMENT='评价表';

-- ----------------------------
-- Records of comment
-- ----------------------------
INSERT INTO `comment` (`id`,`goods_id`,`order_id`,`user_id`,`rating`,`content`,`reply`,`status`,`create_time`)  VALUES ('1','1','1','2',5,'封面干净内页无缺，价格合理。','谢谢支持～',1,'2026-04-29 16:00:00');
INSERT INTO `comment` (`id`,`goods_id`,`order_id`,`user_id`,`rating`,`content`,`reply`,`status`,`create_time`)  VALUES ('2','4','2','3',5,'鞋子成色与描述一致，沟通顺畅。',NULL,1,'2026-05-01 10:20:00');
INSERT INTO `comment` (`id`,`goods_id`,`order_id`,`user_id`,`rating`,`content`,`reply`,`status`,`create_time`)  VALUES ('3','7','3','5',4,'音色满意，赠品齐全，箱体略有小划痕。','多谢反馈，会继续包装加固。',1,'2026-05-02 13:40:00');
INSERT INTO `comment` (`id`,`goods_id`,`order_id`,`user_id`,`rating`,`content`,`reply`,`status`,`create_time`)  VALUES ('4','3','4','6',5,'夜间运行很安静，储物空间够用。',NULL,1,'2026-05-03 10:10:00');
INSERT INTO `comment` (`id`,`goods_id`,`order_id`,`user_id`,`rating`,`content`,`reply`,`status`,`create_time`)  VALUES ('5','10','5','1',5,'未开封正品，价格实惠。',NULL,1,'2026-05-03 15:00:00');
INSERT INTO `comment` (`id`,`goods_id`,`order_id`,`user_id`,`rating`,`content`,`reply`,`status`,`create_time`)  VALUES ('6','5','6','8',5,'这个很超值，内容很好',NULL,1,'2026-05-05 21:26:01');
INSERT INTO `comment` (`id`,`goods_id`,`order_id`,`user_id`,`rating`,`content`,`reply`,`status`,`create_time`)  VALUES ('7','11','13','6',5,'质量很好，是正版的',NULL,1,'2026-05-05 22:59:24');
-- ----------------------------
-- Table structure for table favorite
-- ----------------------------
DROP TABLE IF EXISTS `favorite`;
CREATE TABLE `favorite` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '收藏ID',
  `user_id` int(11) NOT NULL COMMENT '用户编号',
  `goods_id` int(11) NOT NULL COMMENT '商品编号',
  `create_time` datetime NOT NULL COMMENT '收藏时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_user_goods` (`user_id`,`goods_id`)
) ENGINE=InnoDB AUTO_INCREMENT=15 DEFAULT CHARSET=utf8 COMMENT='收藏表';

-- ----------------------------
-- Records of favorite
-- ----------------------------
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('1','1','2','2026-05-02 09:05:00');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('2','1','8','2026-05-03 08:07:00');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('3','2','7','2026-05-03 07:52:00');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('4','3','8','2026-05-03 06:54:00');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('5','4','2','2026-05-01 06:53:00');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('6','5','7','2026-05-01 06:53:00');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('7','6','8','2026-05-01 06:53:00');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('8','7','11','2026-05-01 06:53:00');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('9','8','2','2026-05-01 06:53:00');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('10','9','6','2026-05-01 06:53:00');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('11','2','11','2026-05-05 20:03:09');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('12','8','3','2026-05-05 21:45:08');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('13','6','3','2026-05-05 22:55:24');
INSERT INTO `favorite` (`id`,`user_id`,`goods_id`,`create_time`)  VALUES ('14','6','11','2026-05-05 22:55:47');
-- ----------------------------
-- Table structure for table feedback
-- ----------------------------
DROP TABLE IF EXISTS `feedback`;
CREATE TABLE `feedback` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '反馈ID',
  `user_id` int(11) NOT NULL COMMENT '用户编号',
  `type` varchar(30) DEFAULT '建议' COMMENT '反馈类型',
  `title` varchar(200) NOT NULL COMMENT '标题',
  `content` text NOT NULL COMMENT '内容',
  `reply` text COMMENT '管理员回复',
  `status` tinyint(4) NOT NULL DEFAULT '0' COMMENT '处理状态',
  `create_time` datetime NOT NULL COMMENT '提交时间',
  PRIMARY KEY (`id`),
  KEY `idx_user` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8 COMMENT='意见反馈表';

-- ----------------------------
-- Records of feedback
-- ----------------------------
INSERT INTO `feedback` (`id`,`user_id`,`type`,`title`,`content`,`reply`,`status`,`create_time`)  VALUES ('1','1','建议','希望增加夜间主题','浏览商品时间较长时亮色略刺眼，建议夜间模式切换。','已记录后续版本评审。',1,'2026-05-03 06:53:00');
INSERT INTO `feedback` (`id`,`user_id`,`type`,`title`,`content`,`reply`,`status`,`create_time`)  VALUES ('2','2','投诉','图片偶尔加载偏慢','晚高峰点开详情图要等几秒才出来。','已优化静态资源链路，会持续观察。',1,'2026-05-03 06:53:00');
INSERT INTO `feedback` (`id`,`user_id`,`type`,`title`,`content`,`reply`,`status`,`create_time`)  VALUES ('3','3','咨询','卖家认证如何申请','想申请校方认证徽章需要递交哪些资料？','请将学工信息发至站内邮箱核验。',1,'2026-05-03 06:53:00');
INSERT INTO `feedback` (`id`,`user_id`,`type`,`title`,`content`,`reply`,`status`,`create_time`)  VALUES ('4','4','建议','支持校园一卡通代扣','线上支付能否绑定校园卡更便捷。',NULL,0,'2026-05-04 09:20:00');
INSERT INTO `feedback` (`id`,`user_id`,`type`,`title`,`content`,`reply`,`status`,`create_time`)  VALUES ('5','5','其他','搜索结果为空时的推荐','无匹配条目时如能推荐邻近分类会更好。',NULL,0,'2026-05-04 10:10:00');
INSERT INTO `feedback` (`id`,`user_id`,`type`,`title`,`content`,`reply`,`status`,`create_time`)  VALUES ('6','6','投诉','议价骚扰问题','同一人反复砍价不成交能否拉黑。','可在会话内举报并由运营处理。',1,'2026-05-03 06:53:00');
INSERT INTO `feedback` (`id`,`user_id`,`type`,`title`,`content`,`reply`,`status`,`create_time`)  VALUES ('7','7','建议','增加毕业专题专区','希望「毕业转出」能快速筛选。',NULL,0,'2026-05-04 08:52:00');
INSERT INTO `feedback` (`id`,`user_id`,`type`,`title`,`content`,`reply`,`status`,`create_time`)  VALUES ('8','8','咨询','交易记录导出','可否导出excel对账。','当前可在订单页筛选后截图清单，导出功能规划中。',1,'2026-05-03 06:53:00');
-- ----------------------------
-- Table structure for table goods
-- ----------------------------
DROP TABLE IF EXISTS `goods`;
CREATE TABLE `goods` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '商品ID',
  `title` varchar(200) NOT NULL COMMENT '商品标题',
  `category_id` int(11) NOT NULL COMMENT '分类编号',
  `seller_id` int(11) NOT NULL COMMENT '卖家编号',
  `price` decimal(10,2) NOT NULL COMMENT '售价',
  `original_price` decimal(10,2) DEFAULT NULL COMMENT '原价',
  `stock` int(11) NOT NULL DEFAULT '1' COMMENT '库存数量',
  `cover` varchar(255) DEFAULT NULL COMMENT '封面图路径',
  `images` text COMMENT '商品图集',
  `description` text COMMENT '商品描述',
  `condition` varchar(20) DEFAULT '九成新' COMMENT '新旧程度',
  `status` varchar(20) NOT NULL DEFAULT '待审核' COMMENT '商品状态',
  `view_count` int(11) NOT NULL DEFAULT '0' COMMENT '浏览次数',
  `favorite_count` int(11) NOT NULL DEFAULT '0' COMMENT '收藏次数',
  `create_time` datetime NOT NULL COMMENT '发布时间',
  PRIMARY KEY (`id`),
  KEY `idx_category` (`category_id`),
  KEY `idx_seller` (`seller_id`),
  KEY `idx_status` (`status`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8 COMMENT='商品表';

-- ----------------------------
-- Records of goods
-- ----------------------------
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('1','高等数学教材（同济第七版）','1','1',18.00,45.00,'1','/upload/goods_math.jpg','["/upload/goods_math.jpg","/upload/goods_math2.jpg"]','九成新无笔记，附习题思路摘要，理工科常用。','九成新','上架','9','3','2026-04-28 10:00:00');
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('2','小米笔记本Air 13.3寸','2','2',2380.00,4999.00,'1','/upload/goods_laptop.jpg','["/upload/goods_laptop.jpg","/upload/goods_laptop2.jpg"]','i5 八代 8G 512G，日常使用流畅，原装充电器齐全。','八成新','上架','9','7','2026-04-28 14:20:00');
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('3','宿舍桌面小冰箱（38L）','3','3',268.00,599.00,'0','/upload/goods_fridge.jpg','["/upload/goods_fridge.jpg"]','低音运行，寝室零食饮料收纳足够。','九成新','上架','6','4','2026-04-29 09:00:00');
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('4','耐克跑步鞋 42码','4','4',188.00,699.00,'1','/upload/goods_shoes.jpg','["/upload/goods_shoes.jpg","/upload/goods_shoes2.jpg"]','短途跑步几次，成色新，鞋底磨损很轻。','九成新','上架','8','4','2026-04-29 11:30:00');
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('5','大学英语四级真题试卷','1','5',12.00,35.00,'1','/upload/goods_cet4.jpg','["/upload/goods_cet4.jpg"]','多套真题附解析，部分页有铅笔痕迹可擦除。','八成新','已售','3','1','2026-04-29 13:45:00');
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('6','羽毛球拍（胜利挑战系列）','5','6',120.00,360.00,'1','/upload/goods_badminton.jpg','["/upload/goods_badminton.jpg", "/upload/87d4be8e5289412b899dbad8b79aa668.jpg"]','使用半年弦面完好，送拍包备用线一根。','九成新','上架','6','6','2026-04-30 10:00:00');
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('7','民谣吉他入门级套装','6','7',460.00,980.00,'1','/upload/goods_guitar.jpg','["/upload/goods_guitar.jpg","/upload/goods_guitar2.jpg"]','原装包、校音器与变调夹，适合零基础练习。','九成新','上架','8','8','2026-04-30 15:30:00');
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('8','平板电脑 64G WLAN','2','8',2800.00,4799.00,'1','/upload/goods_ipad.jpg','["/upload/goods_ipad.jpg","/upload/goods_ipad2.jpg"]','贴膜保护壳齐备，外壳细微使用痕迹，电池健康良好。','九成新','上架','13','5','2026-05-01 10:15:00');
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('9','轻薄羽绒服男款M','4','9',148.00,499.00,'1','/upload/goods_jacket.jpg','["/upload/goods_jacket.jpg"]','当季收编一件，防寒轻便，试穿次数极少。','九成新','上架','2','4','2026-05-01 13:40:00');
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('10','洁面套装未拆封','7','10',35.00,89.00,'2','/upload/goods_face.jpg','["/upload/goods_face.jpg"]','正装两支未开封，质保期内在售同款。','全新','上架','9','2','2026-05-02 09:20:00');
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('11','考研政治要点手册','1','2',48.00,88.00,'0','/upload/goods_zz.jpg','["/upload/goods_zz.jpg"]','划有章节提示与知识脉络，适合自己梳理背诵。','八成新','已售','6','11','2026-05-02 11:50:00');
INSERT INTO `goods` (`id`,`title`,`category_id`,`seller_id`,`price`,`original_price`,`stock`,`cover`,`images`,`description`,`condition`,`status`,`view_count`,`favorite_count`,`create_time`)  VALUES ('12','宿舍收纳四层抽屉柜','3','4',45.00,128.00,'1','/upload/goods_cabinet.jpg','["/upload/goods_cabinet.jpg"]','加厚塑料四层抽屉，小件杂物分类清晰。','八成新','上架','3','1','2026-05-03 16:10:00');
-- ----------------------------
-- Table structure for table login_log
-- ----------------------------
DROP TABLE IF EXISTS `login_log`;
CREATE TABLE `login_log` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '日志ID',
  `user_id` int(11) DEFAULT NULL COMMENT '用户编号',
  `username` varchar(50) NOT NULL COMMENT '登录账号',
  `ip` varchar(50) DEFAULT NULL COMMENT '登录IP',
  `ua` varchar(500) DEFAULT NULL COMMENT '浏览器UA',
  `login_time` datetime NOT NULL COMMENT '登录时间',
  `result` varchar(20) NOT NULL DEFAULT '成功' COMMENT '登录结果',
  PRIMARY KEY (`id`),
  KEY `idx_username` (`username`),
  KEY `idx_login_time` (`login_time`)
) ENGINE=InnoDB AUTO_INCREMENT=25 DEFAULT CHARSET=utf8 COMMENT='登录日志表';

-- ----------------------------
-- Records of login_log
-- ----------------------------
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('1','1','user01','10.0.1.23','Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/124.0','2026-04-26 09:00:00','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('2','2','user02','10.0.1.45','Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Safari/17.0','2026-04-26 17:05:00','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('3','3','user03','10.0.2.11','Mozilla/5.0 (Linux; Android 13) Chrome/124.0','2026-04-28 06:53:00','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('4',NULL,'user99','10.0.3.22','Mozilla/5.0 (Windows NT 10.0) Chrome/124.0','2026-05-05 06:53:00','失败');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('5','4','user04','10.0.1.77','Mozilla/5.0 (iPhone) Safari/17.0','2026-04-30 06:53:00','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('6','5','user05','10.0.2.89','Mozilla/5.0 (Windows NT 10.0) Edge/124.0','2026-05-01 06:53:00','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('7','6','user06','10.0.3.40','Mozilla/5.0 (Macintosh) Chrome/124.0','2026-05-01 06:53:00','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('8','7','user07','10.0.1.12','Mozilla/5.0 (Windows NT 10.0) Firefox/125.0','2026-05-02 06:53:00','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('9',NULL,'admin','10.0.0.1','Mozilla/5.0 (Windows NT 10.0) Chrome/124.0','2026-05-03 06:53:00','失败');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('10','1','user01','10.0.1.23','Mozilla/5.0 (Windows NT 10.0) Chrome/124.0','2026-05-04 06:53:00','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('11','8','user08','10.0.2.55','Mozilla/5.0 (Linux; Android 13) Chrome/124.0','2026-05-04 06:53:00','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('12','9','user09','10.0.3.14','Mozilla/5.0 (Windows NT 10.0) Chrome/124.0','2026-05-05 08:53:00','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('13',NULL,'admin','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 19:58:39','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('14','2','user02','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 20:01:49','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('15',NULL,'admin','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 20:17:26','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('16','8','user08','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 20:25:54','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('17',NULL,'admin','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 21:51:44','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('18',NULL,'admin','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 22:50:51','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('19','6','user06','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 22:55:18','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('20',NULL,'admin','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 22:57:49','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('21',NULL,'admin','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 22:58:02','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('22','2','user02','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 22:58:29','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('23','6','user06','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 22:59:08','成功');
INSERT INTO `login_log` (`id`,`user_id`,`username`,`ip`,`ua`,`login_time`,`result`)  VALUES ('24',NULL,'admin','127.0.0.1','Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36','2026-05-05 22:59:46','成功');
-- ----------------------------
-- Table structure for table notice
-- ----------------------------
DROP TABLE IF EXISTS `notice`;
CREATE TABLE `notice` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '公告ID',
  `title` varchar(200) NOT NULL COMMENT '公告标题',
  `content` text NOT NULL COMMENT '公告内容',
  `admin_id` int(11) NOT NULL COMMENT '发布人编号',
  `top` tinyint(4) NOT NULL DEFAULT '0' COMMENT '是否置顶',
  `status` tinyint(4) NOT NULL DEFAULT '1' COMMENT '状态',
  `create_time` datetime NOT NULL COMMENT '发布时间',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8 COMMENT='系统公告表';

-- ----------------------------
-- Records of notice
-- ----------------------------
INSERT INTO `notice` (`id`,`title`,`content`,`admin_id`,`top`,`status`,`create_time`)  VALUES ('1','平台规范上线说明','请同学诚信发布闲置物品，描述与实拍一致利于成交。','1',1,1,'2026-04-29 06:53:00');
INSERT INTO `notice` (`id`,`title`,`content`,`admin_id`,`top`,`status`,`create_time`)  VALUES ('2','毕业季专区预告','五月下旬将开放毕业季转让专区，手续费阶段性减免。','1',1,1,'2026-04-30 06:53:00');
INSERT INTO `notice` (`id`,`title`,`content`,`admin_id`,`top`,`status`,`create_time`)  VALUES ('3','商品实拍图指南','首图建议使用白底横图并附细节，避免违规下架。','1',0,1,'2026-05-03 06:53:00');
INSERT INTO `notice` (`id`,`title`,`content`,`admin_id`,`top`,`status`,`create_time`)  VALUES ('4','防私下交易提示','勿脱离平台交割，谨防诈骗与财产损失。','2',0,1,'2026-05-03 06:53:00');
INSERT INTO `notice` (`id`,`title`,`content`,`admin_id`,`top`,`status`,`create_time`)  VALUES ('5','近期维护窗口','计划凌晨低峰升级统计服务，请以站内通知为准。','2',0,1,'2026-05-04 06:53:00');
INSERT INTO `notice` (`id`,`title`,`content`,`admin_id`,`top`,`status`,`create_time`)  VALUES ('6','分类扩展通知','运动与艺术类分类上新，可按属性筛选。','1',0,1,'2026-05-03 06:53:00');
INSERT INTO `notice` (`id`,`title`,`content`,`admin_id`,`top`,`status`,`create_time`)  VALUES ('8','邮箱绑定找回密码','请完善绑定邮箱便于自助找回登录密码。','1',0,1,'2026-05-05 06:53:00');
-- ----------------------------
-- Table structure for table orders
-- ----------------------------
DROP TABLE IF EXISTS `orders`;
CREATE TABLE `orders` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '订单ID',
  `order_no` varchar(50) NOT NULL COMMENT '订单编号',
  `goods_id` int(11) NOT NULL COMMENT '商品编号',
  `buyer_id` int(11) NOT NULL COMMENT '买家编号',
  `seller_id` int(11) NOT NULL COMMENT '卖家编号',
  `amount` decimal(10,2) NOT NULL COMMENT '订单金额',
  `status` varchar(20) NOT NULL DEFAULT '待付款' COMMENT '订单状态',
  `address` varchar(255) DEFAULT NULL COMMENT '收货地址',
  `remark` varchar(500) DEFAULT NULL COMMENT '买家备注',
  `pay_time` datetime DEFAULT NULL COMMENT '付款时间',
  `finish_time` datetime DEFAULT NULL COMMENT '完成时间',
  `create_time` datetime NOT NULL COMMENT '下单时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_order_no` (`order_no`),
  KEY `idx_buyer` (`buyer_id`),
  KEY `idx_seller` (`seller_id`),
  KEY `idx_goods` (`goods_id`)
) ENGINE=InnoDB AUTO_INCREMENT=14 DEFAULT CHARSET=utf8 COMMENT='订单表';

-- ----------------------------
-- Records of orders
-- ----------------------------
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('1','CM202604280001','1','2','1',18.00,'已完成','主校区A栋302','周末方便面交','2026-04-28 10:35:00','2026-04-29 15:00:00','2026-04-28 10:28:00');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('2','CM202604290001','4','3','4',188.00,'已完成','西校区B栋405','放门口代收即可','2026-04-29 11:20:00','2026-05-01 09:45:00','2026-04-29 11:02:00');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('3','CM202604300001','7','5','7',460.00,'已完成','南校区C栋208','请带好琴包','2026-04-30 09:40:00','2026-05-02 11:05:00','2026-04-30 09:32:00');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('4','CM202604300002','3','6','3',268.00,'已完成','主校区D栋601',NULL,'2026-04-30 14:25:00','2026-05-03 09:50:00','2026-04-30 14:18:00');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('5','CM202605010001','10','1','10',35.00,'已完成','主校区A栋302',NULL,'2026-05-01 09:55:00','2026-05-03 14:40:00','2026-05-01 09:48:00');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('6','CM202605020001','5','8','5',12.00,'已完成','西校区B栋405','尽快发出','2026-05-02 13:05:00','2026-05-05 21:25:50','2026-05-02 13:00:00');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('7','CM202605030001','6','9','6',120.00,'待收货','主校区A栋105',NULL,'2026-05-03 09:55:00',NULL,'2026-05-03 09:47:00');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('8','CM202605040001','9','10','9',148.00,'待发货','南校区C栋308','请周一派送',NULL,NULL,'2026-05-04 11:08:00');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('9','CM202605040002','11','1','2',48.00,'待付款','主校区A栋302',NULL,NULL,NULL,'2026-05-04 14:20:00');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('10','CM202605040003','8','4','8',2800.00,'已取消','主校区D栋601','预算收紧暂不需要',NULL,NULL,'2026-05-04 15:06:00');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('11','CM202605050001','2','7','2',2380.00,'待收货','东校区E栋210','原装充电器齐备','2026-05-05 09:52:00',NULL,'2026-05-05 09:45:00');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('12','CM20260505214518662','3','8','3',268.00,'待发货','5号宿舍楼503','','2026-05-05 21:45:18',NULL,'2026-05-05 21:45:18');
INSERT INTO `orders` (`id`,`order_no`,`goods_id`,`buyer_id`,`seller_id`,`amount`,`status`,`address`,`remark`,`pay_time`,`finish_time`,`create_time`)  VALUES ('13','CM20260505225555472','11','6','2',48.00,'已完成','3号宿舍楼307','','2026-05-05 22:55:55','2026-05-05 22:59:15','2026-05-05 22:55:55');
-- ----------------------------
-- Table structure for table user
-- ----------------------------
DROP TABLE IF EXISTS `user`;
CREATE TABLE `user` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '用户ID',
  `username` varchar(50) NOT NULL COMMENT '用户名',
  `password` varchar(100) NOT NULL COMMENT '登录密码',
  `real_name` varchar(50) DEFAULT NULL COMMENT '真实姓名',
  `phone` varchar(20) DEFAULT NULL COMMENT '手机号',
  `email` varchar(100) DEFAULT NULL COMMENT '邮箱',
  `avatar` varchar(255) DEFAULT NULL COMMENT '头像路径',
  `gender` varchar(10) DEFAULT NULL COMMENT '性别',
  `campus` varchar(100) DEFAULT NULL COMMENT '所在校区',
  `role` varchar(20) NOT NULL DEFAULT 'user' COMMENT '角色',
  `status` tinyint(4) NOT NULL DEFAULT '1' COMMENT '状态',
  `create_time` datetime NOT NULL COMMENT '创建时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8 COMMENT='用户表';

-- ----------------------------
-- Records of user
-- ----------------------------
INSERT INTO `user` (`id`,`username`,`password`,`real_name`,`phone`,`email`,`avatar`,`gender`,`campus`,`role`,`status`,`create_time`)  VALUES ('1','user01','$2b$12$G7dlmTeZhXocAcWu33yFUuaTsf3bfwZgY1T5CC7ZltbpZSHm8e5N2','陈志远','13801010001','user01@campus.edu.cn','/upload/avatar_001.jpg','男','主校区','user',1,'2026-04-28 10:20:00');
INSERT INTO `user` (`id`,`username`,`password`,`real_name`,`phone`,`email`,`avatar`,`gender`,`campus`,`role`,`status`,`create_time`)  VALUES ('2','user02','$2b$12$G7dlmTeZhXocAcWu33yFUuaTsf3bfwZgY1T5CC7ZltbpZSHm8e5N2','林雨萱','13801010002','user02@campus.edu.cn','/upload/avatar_002.jpg','女','东校区','user',1,'2026-04-28 14:10:00');
INSERT INTO `user` (`id`,`username`,`password`,`real_name`,`phone`,`email`,`avatar`,`gender`,`campus`,`role`,`status`,`create_time`)  VALUES ('3','user03','$2b$12$G7dlmTeZhXocAcWu33yFUuaTsf3bfwZgY1T5CC7ZltbpZSHm8e5N2','黄俊杰','13801010003','user03@campus.edu.cn','/upload/avatar_003.jpg','男','西校区','user',1,'2026-04-29 09:05:00');
INSERT INTO `user` (`id`,`username`,`password`,`real_name`,`phone`,`email`,`avatar`,`gender`,`campus`,`role`,`status`,`create_time`)  VALUES ('4','user04','$2b$12$G7dlmTeZhXocAcWu33yFUuaTsf3bfwZgY1T5CC7ZltbpZSHm8e5N2','刘诗涵','13801010004','user04@campus.edu.cn','/upload/avatar_004.jpg','女','主校区','user',1,'2026-04-29 15:40:00');
INSERT INTO `user` (`id`,`username`,`password`,`real_name`,`phone`,`email`,`avatar`,`gender`,`campus`,`role`,`status`,`create_time`)  VALUES ('5','user05','$2b$12$G7dlmTeZhXocAcWu33yFUuaTsf3bfwZgY1T5CC7ZltbpZSHm8e5N2','杨子轩','13801010005','user05@campus.edu.cn','/upload/avatar_005.jpg','男','南校区','user',1,'2026-04-30 11:25:00');
INSERT INTO `user` (`id`,`username`,`password`,`real_name`,`phone`,`email`,`avatar`,`gender`,`campus`,`role`,`status`,`create_time`)  VALUES ('6','user06','$2b$12$G7dlmTeZhXocAcWu33yFUuaTsf3bfwZgY1T5CC7ZltbpZSHm8e5N2','吴佳颖','13801010006','user06@campus.edu.cn','/upload/avatar_006.jpg','女','主校区','user',1,'2026-04-30 16:50:00');
INSERT INTO `user` (`id`,`username`,`password`,`real_name`,`phone`,`email`,`avatar`,`gender`,`campus`,`role`,`status`,`create_time`)  VALUES ('7','user07','$2b$12$G7dlmTeZhXocAcWu33yFUuaTsf3bfwZgY1T5CC7ZltbpZSHm8e5N2','周天翔','13801010007','user07@campus.edu.cn','/upload/avatar_007.jpg','男','东校区','user',1,'2026-05-01 09:15:00');
INSERT INTO `user` (`id`,`username`,`password`,`real_name`,`phone`,`email`,`avatar`,`gender`,`campus`,`role`,`status`,`create_time`)  VALUES ('8','user08','$2b$12$G7dlmTeZhXocAcWu33yFUuaTsf3bfwZgY1T5CC7ZltbpZSHm8e5N2','周婉清','13801010008','user08@campus.edu.cn','/upload/avatar_008.jpg','女','西校区','user',1,'2026-05-01 13:00:00');
INSERT INTO `user` (`id`,`username`,`password`,`real_name`,`phone`,`email`,`avatar`,`gender`,`campus`,`role`,`status`,`create_time`)  VALUES ('9','user09','$2b$12$G7dlmTeZhXocAcWu33yFUuaTsf3bfwZgY1T5CC7ZltbpZSHm8e5N2','孙伟明','13801010009','user09@campus.edu.cn','/upload/avatar_009.jpg','男','主校区','user',1,'2026-05-02 10:30:00');
INSERT INTO `user` (`id`,`username`,`password`,`real_name`,`phone`,`email`,`avatar`,`gender`,`campus`,`role`,`status`,`create_time`)  VALUES ('10','user10','$2b$12$G7dlmTeZhXocAcWu33yFUuaTsf3bfwZgY1T5CC7ZltbpZSHm8e5N2','徐若涵','13801010010','user10@campus.edu.cn','/upload/avatar_010.jpg','女','南校区','user',1,'2026-05-02 14:45:00');
-- ----------------------------
-- Table structure for table chat_conversation
-- ----------------------------
DROP TABLE IF EXISTS `chat_conversation`;
CREATE TABLE `chat_conversation` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '会话ID',
  `goods_id` int(11) NOT NULL COMMENT '商品编号',
  `buyer_id` int(11) NOT NULL COMMENT '买家编号',
  `seller_id` int(11) NOT NULL COMMENT '卖家编号',
  `last_message` varchar(500) DEFAULT NULL COMMENT '最后一条消息',
  `last_time` datetime DEFAULT NULL COMMENT '最后消息时间',
  `buyer_unread` int(11) NOT NULL DEFAULT '0' COMMENT '买家未读数',
  `seller_unread` int(11) NOT NULL DEFAULT '0' COMMENT '卖家未读数',
  `create_time` datetime NOT NULL COMMENT '创建时间',
  PRIMARY KEY (`id`),
  UNIQUE KEY `uk_goods_buyer_seller` (`goods_id`,`buyer_id`,`seller_id`),
  KEY `idx_buyer` (`buyer_id`),
  KEY `idx_seller` (`seller_id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8 COMMENT='交易沟通会话表';

-- ----------------------------
-- Records of chat_conversation
-- ----------------------------
INSERT INTO `chat_conversation` (`id`,`goods_id`,`buyer_id`,`seller_id`,`last_message`,`last_time`,`buyer_unread`,`seller_unread`,`create_time`) VALUES (1,2,1,2,'我看到您对「小米笔记本Air」感兴趣，有什么问题可以随时咨询我哦！','2026-05-05 09:50:00',0,1,'2026-05-05 09:40:00');
INSERT INTO `chat_conversation` (`id`,`goods_id`,`buyer_id`,`seller_id`,`last_message`,`last_time`,`buyer_unread`,`seller_unread`,`create_time`) VALUES (2,7,5,7,'琴包和调音器都在，今晚可以看货。','2026-05-04 19:30:00',1,0,'2026-05-04 18:20:00');
INSERT INTO `chat_conversation` (`id`,`goods_id`,`buyer_id`,`seller_id`,`last_message`,`last_time`,`buyer_unread`,`seller_unread`,`create_time`) VALUES (3,11,6,2,'可以，政治手册今晚在三号楼门口交接。','2026-05-05 22:57:00',0,0,'2026-05-05 22:52:00');
-- ----------------------------
-- Table structure for table chat_message
-- ----------------------------
DROP TABLE IF EXISTS `chat_message`;
CREATE TABLE `chat_message` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '消息ID',
  `conversation_id` int(11) NOT NULL COMMENT '会话编号',
  `sender_id` int(11) NOT NULL COMMENT '发送人编号',
  `receiver_id` int(11) NOT NULL COMMENT '接收人编号',
  `content` varchar(1000) NOT NULL COMMENT '消息内容',
  `read_flag` tinyint(4) NOT NULL DEFAULT '0' COMMENT '是否已读',
  `create_time` datetime NOT NULL COMMENT '发送时间',
  PRIMARY KEY (`id`),
  KEY `idx_conversation` (`conversation_id`),
  KEY `idx_receiver` (`receiver_id`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8 COMMENT='交易沟通消息表';

-- ----------------------------
-- Records of chat_message
-- ----------------------------
INSERT INTO `chat_message` (`id`,`conversation_id`,`sender_id`,`receiver_id`,`content`,`read_flag`,`create_time`) VALUES (1,1,1,2,'你好，电脑电池续航怎么样？',1,'2026-05-05 09:40:00');
INSERT INTO `chat_message` (`id`,`conversation_id`,`sender_id`,`receiver_id`,`content`,`read_flag`,`create_time`) VALUES (2,1,2,1,'日常文档和网课大概能用四小时左右。',1,'2026-05-05 09:44:00');
INSERT INTO `chat_message` (`id`,`conversation_id`,`sender_id`,`receiver_id`,`content`,`read_flag`,`create_time`) VALUES (3,1,2,1,'我看到您对「小米笔记本Air」感兴趣，有什么问题可以随时咨询我哦！',0,'2026-05-05 09:50:00');
INSERT INTO `chat_message` (`id`,`conversation_id`,`sender_id`,`receiver_id`,`content`,`read_flag`,`create_time`) VALUES (4,2,5,7,'吉他今晚能看货吗？',1,'2026-05-04 18:20:00');
INSERT INTO `chat_message` (`id`,`conversation_id`,`sender_id`,`receiver_id`,`content`,`read_flag`,`create_time`) VALUES (5,2,7,5,'琴包和调音器都在，今晚可以看货。',0,'2026-05-04 19:30:00');
INSERT INTO `chat_message` (`id`,`conversation_id`,`sender_id`,`receiver_id`,`content`,`read_flag`,`create_time`) VALUES (6,3,6,2,'政治手册还在吗？可以今晚拿吗？',1,'2026-05-05 22:52:00');
INSERT INTO `chat_message` (`id`,`conversation_id`,`sender_id`,`receiver_id`,`content`,`read_flag`,`create_time`) VALUES (7,3,2,6,'可以，政治手册今晚在三号楼门口交接。',1,'2026-05-05 22:57:00');
-- ----------------------------
-- Table structure for table forum_post
-- ----------------------------
DROP TABLE IF EXISTS `forum_post`;
CREATE TABLE `forum_post` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '帖子ID',
  `user_id` int(11) NOT NULL COMMENT '发布用户编号',
  `title` varchar(200) NOT NULL COMMENT '帖子标题',
  `content` text NOT NULL COMMENT '帖子内容',
  `post_type` varchar(20) NOT NULL DEFAULT '交流' COMMENT '帖子类型',
  `view_count` int(11) NOT NULL DEFAULT '0' COMMENT '浏览次数',
  `reply_count` int(11) NOT NULL DEFAULT '0' COMMENT '回复次数',
  `top` tinyint(4) NOT NULL DEFAULT '0' COMMENT '是否置顶',
  `status` tinyint(4) NOT NULL DEFAULT '1' COMMENT '状态',
  `create_time` datetime NOT NULL COMMENT '发布时间',
  `update_time` datetime DEFAULT NULL COMMENT '更新时间',
  PRIMARY KEY (`id`),
  KEY `idx_user` (`user_id`),
  KEY `idx_type` (`post_type`),
  KEY `idx_status` (`status`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8 COMMENT='校园论坛帖子表';

-- ----------------------------
-- Records of forum_post
-- ----------------------------
INSERT INTO `forum_post` (`id`,`user_id`,`title`,`content`,`post_type`,`view_count`,`reply_count`,`top`,`status`,`create_time`,`update_time`) VALUES (1,1,'求购二手自行车一辆','预算300以内，主校区自提，最好带锁。','求购',36,2,1,1,'2026-05-01 10:00:00','2026-05-01 12:30:00');
INSERT INTO `forum_post` (`id`,`user_id`,`title`,`content`,`post_type`,`view_count`,`reply_count`,`top`,`status`,`create_time`,`update_time`) VALUES (2,4,'急出宿舍收纳箱和台灯','毕业搬宿舍，今晚可打包带走，价格可谈。','急出',28,1,0,1,'2026-05-02 15:20:00','2026-05-02 16:00:00');
INSERT INTO `forum_post` (`id`,`user_id`,`title`,`content`,`post_type`,`view_count`,`reply_count`,`top`,`status`,`create_time`,`update_time`) VALUES (3,6,'电子产品交易建议当面验机','建议大家交易平板、电脑时检查序列号、电池和配件。','交流',52,2,0,1,'2026-05-03 09:10:00','2026-05-03 11:25:00');
INSERT INTO `forum_post` (`id`,`user_id`,`title`,`content`,`post_type`,`view_count`,`reply_count`,`top`,`status`,`create_time`,`update_time`) VALUES (4,8,'求购考研数学资料','需要近两年真题和强化讲义，西校区优先。','求购',19,1,0,1,'2026-05-04 13:40:00','2026-05-04 14:05:00');
INSERT INTO `forum_post` (`id`,`user_id`,`title`,`content`,`post_type`,`view_count`,`reply_count`,`top`,`status`,`create_time`,`update_time`) VALUES (5,9,'急出羽毛球拍备用线','买多了一卷备用线，低价出。','急出',15,0,0,1,'2026-05-05 18:30:00','2026-05-05 18:30:00');
-- ----------------------------
-- Table structure for table forum_reply
-- ----------------------------
DROP TABLE IF EXISTS `forum_reply`;
CREATE TABLE `forum_reply` (
  `id` int(11) NOT NULL AUTO_INCREMENT COMMENT '回复ID',
  `post_id` int(11) NOT NULL COMMENT '帖子编号',
  `user_id` int(11) NOT NULL COMMENT '回复用户编号',
  `content` text NOT NULL COMMENT '回复内容',
  `status` tinyint(4) NOT NULL DEFAULT '1' COMMENT '状态',
  `create_time` datetime NOT NULL COMMENT '回复时间',
  PRIMARY KEY (`id`),
  KEY `idx_post` (`post_id`),
  KEY `idx_user` (`user_id`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8 COMMENT='校园论坛回复表';

-- ----------------------------
-- Records of forum_reply
-- ----------------------------
INSERT INTO `forum_reply` (`id`,`post_id`,`user_id`,`content`,`status`,`create_time`) VALUES (1,1,2,'我有一辆山地车，周末可以看车。',1,'2026-05-01 11:20:00');
INSERT INTO `forum_reply` (`id`,`post_id`,`user_id`,`content`,`status`,`create_time`) VALUES (2,1,5,'建议看一下刹车和轮胎磨损。',1,'2026-05-01 12:30:00');
INSERT INTO `forum_reply` (`id`,`post_id`,`user_id`,`content`,`status`,`create_time`) VALUES (3,2,7,'台灯单出吗？今晚可以自提。',1,'2026-05-02 16:00:00');
INSERT INTO `forum_reply` (`id`,`post_id`,`user_id`,`content`,`status`,`create_time`) VALUES (4,3,3,'补充一点，贵重物品最好保留聊天记录。',1,'2026-05-03 10:05:00');
INSERT INTO `forum_reply` (`id`,`post_id`,`user_id`,`content`,`status`,`create_time`) VALUES (5,3,10,'也可以约在宿管或教学楼大厅交易。',1,'2026-05-03 11:25:00');
INSERT INTO `forum_reply` (`id`,`post_id`,`user_id`,`content`,`status`,`create_time`) VALUES (6,4,2,'我有一本强化讲义，私信你。',1,'2026-05-04 14:05:00');
SET FOREIGN_KEY_CHECKS=1;
